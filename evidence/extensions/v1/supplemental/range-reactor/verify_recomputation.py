#!/usr/bin/env python3
"""Recompute selected historical work reductions from already disclosed records."""
import argparse
import hashlib
import json
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_HASH = "41014b726ceb03175cc67be6c968277d494f652701d4e77e49972a0c3a18be03"
SOURCE_BLOB = "477dc4d740d29db8f478dc40fb952b608fadf938"
PUBLIC_BASE_REVISION = "150d7111b648f64993d88836b16f66f1b22f41a0"
RECOMPUTABLE = ("state_work_reduction_percent", "transition_work_reduction_percent")
REPORTED = ("wall_clock_speedup_x", "cpu_time_speedup_x", "memory_reduction_percent")
METRICS = RECOMPUTABLE + REPORTED

def require(ok, message):
    if not ok:
        raise ValueError(message)

def no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, "duplicate JSON key")
        out[key] = value
    return out

def load(path):
    return json.loads(Path(path).read_bytes(), object_pairs_hook=no_duplicates)

def decimal(value):
    return Decimal(str(value))

def round6(value):
    return value.quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)

def reduction(literal, reduced):
    require(type(literal) is int and type(reduced) is int and literal > 0 and 0 <= reduced <= literal, "invalid work counts")
    return round6(100 * (Decimal(1) - Decimal(reduced) / Decimal(literal)))

def verify(data, source_bytes):
    require(hashlib.sha256(source_bytes).hexdigest() == SOURCE_HASH, "public source SHA-256 mismatch")
    require(hashlib.sha1(f"blob {len(source_bytes)}\0".encode() + source_bytes).hexdigest() == SOURCE_BLOB, "public source Git blob mismatch")
    source = json.loads(source_bytes, object_pairs_hook=no_duplicates)
    require(data["schema"] == "EHCO_RR_PUBLIC_RECOMPUTATION_INPUT_V1", "dataset schema mismatch")
    require(data["evidence_class"] == "PUBLIC_RECORD_ARITHMETIC_ONLY", "evidence class mismatch")
    require(set(data) == {"schema","evidence_class","source","benchmark","semantic_closure","scope","recomputable_from_this_input","reported_only","nonclaims"}, "unexpected dataset fields")
    require(data["source"] == {"repository":"EHCOnomics-Systems/EHCOsystem","revision":PUBLIC_BASE_REVISION,"path":"range-reactor/evidence/operational-closure-v1/PUBLIC_RESULT.json","git_blob_sha":SOURCE_BLOB,"sha256":SOURCE_HASH}, "source binding mismatch")
    s = source["benchmark"]
    b = data["benchmark"]
    source_keys = {"contract","workload_id","workload_sha256","execution_evidence_class","execution_python","measurement_pairs","warmup_pairs","memory_metric_class","literal_states","reduced_states","literal_transitions","reduced_transitions","literal_histories","reduced_histories","semantic_equivalence","physical_result_sha256","result_payload_sha256"}
    require(set(b) == source_keys | {"reported_metrics"}, "unexpected benchmark fields")
    for key in source_keys:
        require(b[key] == s[key], "public input/source mismatch: " + key)
    require(set(b["reported_metrics"]) == set(METRICS), "metric set mismatch")
    for key in METRICS:
        require(decimal(b["reported_metrics"][key]) == decimal(s[key]), "reported result mismatch: " + key)
    require(data["semantic_closure"] == {k:source["semantic_closure"][k] for k in ("selected_tests_passed","selected_tests_failed","scope")}, "semantic closure record mismatch")
    require(data["scope"] == "SELECTED_HISTORICAL_WORKLOAD_ONLY", "scope mismatch")
    require(tuple(data["recomputable_from_this_input"]) == RECOMPUTABLE and tuple(data["reported_only"]) == REPORTED, "verification class mismatch")
    require(isinstance(data["nonclaims"], list) and len(data["nonclaims"]) == 5, "nonclaim boundary missing")
    computed = {"state_work_reduction_percent":reduction(b["literal_states"],b["reduced_states"]),"transition_work_reduction_percent":reduction(b["literal_transitions"],b["reduced_transitions"])}
    for k,v in computed.items():
        require(v == decimal(s[k]), "recomputation mismatch: " + k)
    require(b["literal_histories"] == b["reduced_histories"] == 720, "history count mismatch")
    return {"status":"PASS","evidence_class":"PUBLIC_RECORD_ARITHMETIC_ONLY","recomputed":{k:str(v) for k,v in computed.items()},"reported_only":{k:str(s[k]) for k in REPORTED},"history_count_equality":"RECORDED_720_EQUALS_720","semantic_closure":"RECORDED_82_PASS_0_FAIL","fresh_benchmark":"NONE","independent_technical_reproduction":"NOT_ESTABLISHED"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=ROOT/"RECOMPUTATION_INPUT.json")
    p.add_argument("--public-result",type=Path,required=True,help="Exact published PUBLIC_RESULT.json at pinned source revision")
    a = p.parse_args()
    try:
        print(json.dumps(verify(load(a.input),a.public_result.read_bytes()),sort_keys=True))
    except (ValueError,KeyError,TypeError,OSError,ArithmeticError) as exc:
        p.exit(1,"FAIL public record recomputation: "+str(exc)+"\n")

if __name__ == "__main__":
    main()
