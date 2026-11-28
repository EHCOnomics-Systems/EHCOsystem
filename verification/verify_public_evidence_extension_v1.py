#!/usr/bin/env python3
"""Additive public evidence record validation, not a technical rerun."""
from __future__ import annotations
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
sys.dont_write_bytecode = True
from pre_publication_gate import _scan_bytes

ROOT = Path(__file__).resolve().parents[1]
EXT = "evidence/extensions/v1/"
METRICS = "evidence/metrics/v1/METRICS.json"
CARD = "evidence/technology-proof/v1/"
BASE_REGISTRY = "assurance/PUBLIC-CLAIM-REGISTRY.json"
BASE = "150d7111b648f64993d88836b16f66f1b22f41a0"
ACCEPTED_BASE = "666634a271b2254fdefa8076dcb8f960ff2e9e4b"
EXT_ID = "EHCO-PUBLIC-EVIDENCE-EXTENSION-V1"
AS_OF = "2026-10-06"
EXPECTED_OPS = json.loads("{\"evidence/README.md\":\"UPDATE\",\"evidence/metrics/v1/README.md\":\"ADD\",\"evidence/metrics/v1/METRICS.json\":\"ADD\",\"evidence/technology-proof/v1/README.md\":\"ADD\",\"evidence/technology-proof/v1/EHCO_AI_OS.json\":\"ADD\",\"evidence/technology-proof/v1/EHCO_LANGUAGE_MODEL.json\":\"ADD\",\"evidence/technology-proof/v1/EHCO_RANGE_REACTOR.json\":\"ADD\",\"evidence/extensions/v1/CLAIMS.json\":\"ADD\",\"verification/validate_public_metrics_v1.py\":\"ADD\",\"verification/validate_public_technology_proof_v1.py\":\"ADD\",\"verification/verify_public_evidence_extension_v1.py\":\"ADD\"}")
EXPECTED_DEPS = json.loads("{\"runtime/README.md\":\"8618547385176f105022f927ee7a2c8544bd18bf\",\"evidence/runtime/full-flex/v1/README.md\":\"efd0330cbb207289d727f2c2d25051d9b854b995\",\"language-model/README.md\":\"989cf8385e38b1d3c5f8e1edf238bad1957f90bb\",\"language-model/DETERMINISTIC-CAPABILITY-DEMONSTRATION.md\":\"d40bef84eb921eab1a21ec17aca4a55962059131\",\"language-model/evidence/public-test-snapshot-v1/README.md\":\"b952b3d9674b4b3081d3132f0e22d8b4c7a3019a\",\"range-reactor/README.md\":\"4d899c654b42d7c0b0feaa4a21a69ad4b2fc317b\",\"range-reactor/evidence/operational-closure-v1/README.md\":\"28dc2ecd4843225e1585d9fdfd4089f07eb5a84b\",\"range-reactor/evidence/operational-closure-v1/PUBLIC_RESULT.json\":\"477dc4d740d29db8f478dc40fb952b608fadf938\",\"verification/verify_all_public.py\":\"020abd8f6d3430374b97399e4c99e6fa530a5e84\",\"PUBLIC_LAUNCH_BASELINE.json\":\"4263c6d07693bfc4796dabd3737186b5a169f4dd\",\"EHCO_PUBLIC_LAUNCH_BASELINE_V1_ACCEPTED.json\":\"5265c96a3ef40b71dbd0838c60806a6cf5f72ed6\",\"language-model/evidence/public-test-snapshot-v1/MANIFEST.json\":\"603579178eab3f32ab2c207843ffc2ad80b83df8\",\"assurance/PUBLIC-CLAIM-REGISTRY.json\":\"ac13018c64a20a73ce87125620a2abc036b9972d\",\"verification/EHCO_PUBLIC_VERIFICATION_MANIFEST.json\":\"15af3060a3b18ba8b4a014bdbc13cf2d016fbac0\",\"verification/public_disclosure_policy.py\":\"3b164308a3422a6b58117b99f6c9e479d5bc5ba6\",\"verification/pre_publication_gate.py\":\"7bde483ede96e7952a218e069477c86153198426\"}")
EXPECTED_METRICS = json.loads("{\"AIOS_RUNTIME_SOURCE_BINDING_CLOSURE\":[7,7,\"7/7\"],\"AUDIT_CHAIN_EVENT_HASH_VALIDITY\":[585,585,\"585/585\"],\"AUDIT_CHAIN_PREVIOUS_LINK_VALIDITY\":[585,585,\"585/585\"],\"RUNTIME_SEAL_REFERENCE_COVERAGE\":[585,585,\"585/585\"],\"AUDIT_CHAIN_HEAD_RECONCILIATION\":[1,1,\"MATCH\"],\"SESSION_CONTINUITY_RECONCILIATION\":[396,396,\"396/396\"],\"CURRENT_RANGE_THRESHOLD_SATISFACTION\":[5,5,\"5/5\"],\"CURRENT_PROOF_STAGE_CLOSURE\":[6,6,\"6/6\"],\"LM_R028_RELEASE_ARTIFACT_IDENTITY\":[1,1,\"MATCH\"]}")
EXPECTED_CLAIMS = json.loads("{\"AIOS-RUNTIME-SOURCE-BINDING-7OF7\":{\"metric_ids\":[\"AIOS_RUNTIME_SOURCE_BINDING_CLOSURE\"],\"evidence_refs\":[\"evidence/metrics/v1/METRICS.json\",\"runtime/README.md\"],\"public_statement\":\"October 6, 2026 evidence record: All seven implementation artifacts in the declared EHCO AI-OS Runtime binding set matched exact bytes at the identified accepted source revision.\",\"disclosure_ceiling\":\"Seven declared Runtime-bound implementation artifacts only. Historical observation; current Runtime state is not asserted.\"},\"AIOS-AUDIT-CHAIN-585\":{\"metric_ids\":[\"AUDIT_CHAIN_EVENT_HASH_VALIDITY\",\"AUDIT_CHAIN_PREVIOUS_LINK_VALIDITY\",\"RUNTIME_SEAL_REFERENCE_COVERAGE\",\"AUDIT_CHAIN_HEAD_RECONCILIATION\"],\"evidence_refs\":[\"evidence/metrics/v1/METRICS.json\"],\"public_statement\":\"October 6, 2026 evidence record: Across the inspected 585-event Runtime audit chain, event-hash validity was 585/585, expected previous-link validity was 585/585, Runtime-seal reference coverage was 585/585, and the calculated chain head matched the stored head.\",\"disclosure_ceiling\":\"The inspected 585-event Runtime audit chain only; semantic correctness of every underlying decision is not implied. Historical observation; current Runtime state is not asserted.\"},\"AIOS-SESSION-CONTINUITY-396\":{\"metric_ids\":[\"SESSION_CONTINUITY_RECONCILIATION\"],\"evidence_refs\":[\"evidence/metrics/v1/METRICS.json\"],\"public_statement\":\"October 6, 2026 evidence record: All 396 unique audited Runtime session identifiers reconciled to the inspected continuity store.\",\"disclosure_ceiling\":\"The 396 unique audited session identifiers compared with the inspected continuity store. Historical observation; current Runtime state is not asserted. No transcript completeness or semantic continuity claim.\"},\"AIOS-RANGE-PROOF-CURRENT-PACKET\":{\"metric_ids\":[\"CURRENT_RANGE_THRESHOLD_SATISFACTION\",\"CURRENT_PROOF_STAGE_CLOSURE\"],\"evidence_refs\":[\"evidence/metrics/v1/METRICS.json\",\"evidence/runtime/full-flex/v1/README.md\"],\"public_statement\":\"October 6, 2026 evidence record: In the inspected Runtime packet, all five declared Range dimensions cleared their declared thresholds and all six declared proof stages were recorded valid.\",\"disclosure_ceiling\":\"The five declared Range dimensions and six declared proof stages in the inspected packet; no universal Range or legal-proof claim. Historical observation; current Runtime state is not asserted.\"},\"LM-R028-RELEASE-ARTIFACT-IDENTITY\":{\"metric_ids\":[\"LM_R028_RELEASE_ARTIFACT_IDENTITY\"],\"evidence_refs\":[\"evidence/metrics/v1/METRICS.json\",\"language-model/README.md\"],\"public_statement\":\"October 6, 2026 evidence record: The observed Language Model R028 image archive was byte-identical by SHA-256 to the archive identity declared by the release/control record.\",\"disclosure_ceiling\":\"Exact R028 archive identity only; current running-container identity is not asserted. Historical observation; current Runtime state is not asserted. R028 is historical; later R039 source identity and current running image are separate questions.\"}}")
SCOPED = ("evidence/extensions/v1", "evidence/metrics/v1", "evidence/technology-proof/v1")
SUPPLEMENTAL_FILES = json.loads("{\"evidence/extensions/v1/supplemental/range-reactor/RECOMPUTATION_INPUT.json\":\"f29b49dd0beef010376c8520b02514ed67fc2d81\",\"evidence/extensions/v1/supplemental/range-reactor/verify_recomputation.py\":\"665c8125a1680052d9526a711901402f87824c5e\",\"evidence/extensions/v1/supplemental/range-reactor/README.md\":\"576d78ecb00c9e9412e9e910252df50baf74eb5e\",\"evidence/extensions/v1/supplemental/language-model/MACHINE_QUALIFICATION.json\":\"af11330afe3ac286bac4a314db4f35bc517203c9\",\"evidence/extensions/v1/supplemental/language-model/README.md\":\"4fe5c33068a291a2e48c17fed3072e3f41a6318a\",\"evidence/extensions/v1/supplemental/ai-os-runtime/OPERATIONAL_METRICS.json\":\"0c499be53f3c6973a28a69a001acd2b425f30859\",\"evidence/extensions/v1/supplemental/ai-os-runtime/README.md\":\"52afe6ee82c27613132edc334b5098a7d3f65663\",\"evidence/extensions/v1/supplemental/research/REFERENCE_EVIDENCE.json\":\"8f28a1ca3880c964725e773d5e73e0cd6253a947\",\"evidence/extensions/v1/supplemental/research/README.md\":\"3e75e64bbf0a87e740004b88fbf7d895a210531a\"}")
SUPPLEMENTAL_CLAIMS = {x["claim_id"]:x for x in json.loads("[{\"claim_id\":\"RR-HISTORICAL-WORK-RECOMPUTATION\",\"public_statement\":\"The November 27, 2026 recomputation of the previously published selected historical Range Reactor workload yields 96.729688% state-work reduction (1957 to 64) and 90.184049% transition-work reduction (1956 to 192).\",\"evidence_refs\":[\"evidence/extensions/v1/supplemental/range-reactor/RECOMPUTATION_INPUT.json\",\"evidence/extensions/v1/supplemental/range-reactor/verify_recomputation.py\",\"evidence/extensions/v1/supplemental/range-reactor/README.md\",\"range-reactor/evidence/operational-closure-v1/PUBLIC_RESULT.json\"],\"verification_method\":\"Run python3 verification/verify_public_evidence_extension_v1.py from the repository root. The standalone calculation checks the published input and recalculates two work reductions.\",\"disclosure_ceiling\":\"Only published work-count arithmetic is publicly recomputed. Timing, traced Python allocation, 720/720 histories and 82/0 selected tests remain historical recorded results; no new benchmark, general performance, energy or current R2 claim.\",\"as_of_date\":\"2026-11-27\",\"verification_class\":\"PUBLIC_RECORD_ARITHMETIC_ONLY\",\"record_fields\":[\"/benchmark/literal_states\",\"/benchmark/reduced_states\",\"/benchmark/literal_transitions\",\"/benchmark/reduced_transitions\",\"/benchmark/reported_metrics\",\"/benchmark/literal_histories\",\"/benchmark/reduced_histories\",\"/semantic_closure\"]},{\"claim_id\":\"LM-R039-RECORDED-MACHINE-QUALIFICATION\",\"public_statement\":\"November 18, 2026 provider records for bounded LM-R039 source qualification report 2714 full-root passes, 130 focused passes and 11 inherited conversation-stress passes per execution, zero failures in each selection; the accepted control subject records 53 successful and 11 applicability-skipped checks.\",\"evidence_refs\":[\"evidence/extensions/v1/supplemental/language-model/MACHINE_QUALIFICATION.json\",\"evidence/extensions/v1/supplemental/language-model/README.md\"],\"verification_method\":\"Run python3 verification/verify_public_evidence_extension_v1.py from the repository root. Validates the recorded machine-test projection; proprietary test execution requires separately authorized controlled examination.\",\"disclosure_ceiling\":\"Repeated runs and overlapping selections are not additive. Quiet logs lack exact collected node IDs. The source result is not a running artifact, formal conversational maturity, general accuracy, blind or human evaluation.\",\"as_of_date\":\"2026-11-18\",\"verification_class\":\"RECORDED_TEST_RESULTS_NOT_PUBLIC_REEXECUTION\",\"record_fields\":[\"/architecture\",\"/qualification\",\"/formal_maturity\",\"/source_acceptance_scope\"]},{\"claim_id\":\"AIOS-RUNTIME-OBSERVATION-20261127\",\"public_statement\":\"November 27, 2026 read-only observation of a bounded local Runtime assembly: seven declared source artifacts agreed, 721/721 recorded event hashes and previous links validated, 721/721 events carried seal references, the chain head matched and 483/483 unique audited session identifiers reconciled.\",\"evidence_refs\":[\"evidence/extensions/v1/supplemental/ai-os-runtime/OPERATIONAL_METRICS.json\",\"evidence/extensions/v1/supplemental/ai-os-runtime/README.md\"],\"verification_method\":\"Run python3 verification/verify_public_evidence_extension_v1.py from the repository root. Checks the dated recorded projection, not undisclosed event or session bytes; a separate controlled witness may repeat the scoped inspection.\",\"disclosure_ceiling\":\"Latest retained audit event November 17 UTC; no new invocation. Forty distinct seal references, not historic seal validation; no full-image agreement, transcript quality, independent reproduction or live-status claim.\",\"as_of_date\":\"2026-11-27\",\"verification_class\":\"RECORDED_READ_ONLY_OPERATIONAL_OBSERVATION\",\"record_fields\":[\"/observation_date\",\"/last_audit_event_date_utc\",\"/metrics/0\",\"/metrics/1\",\"/metrics/2\",\"/metrics/3\",\"/metrics/4\",\"/metrics/5\",\"/seal_reference_context\"]},{\"claim_id\":\"AIOS-PACKET-RANGE-PROOF-20261127\",\"public_statement\":\"In the retained packet inspected November 27, 2026, five of five declared Range threshold comparisons hold and six of six recorded proof stages are valid. The bounded floor was satisfied; the stronger constitutional floor was not satisfied.\",\"evidence_refs\":[\"evidence/extensions/v1/supplemental/ai-os-runtime/OPERATIONAL_METRICS.json\",\"evidence/extensions/v1/supplemental/ai-os-runtime/README.md\"],\"verification_method\":\"Run python3 verification/verify_public_evidence_extension_v1.py from the repository root. Recomputes the five threshold comparisons and counts the six recorded stage dispositions.\",\"disclosure_ceiling\":\"Selected retained packet only. Public comparison of scores to declared thresholds and counting recorded stage dispositions do not establish a new proof or Runtime authority.\",\"as_of_date\":\"2026-11-27\",\"verification_class\":\"PUBLIC_PACKET_PROJECTION_ARITHMETIC_AND_RECORDED_STAGE_COUNT\",\"record_fields\":[\"/metrics/6\",\"/metrics/7\",\"/range_dimensions\",\"/range_bounded_floor\",\"/range_strong_floor\",\"/proof_stages\"]},{\"claim_id\":\"RESEARCH-43-28-CONDITIONAL-REFERENCE\",\"public_statement\":\"Section 43.28 reference research reports exact bounded proof-family and residual preservation under the declared conditional composition assumptions; a retained reference replay matched its archived output. In all six recorded workloads, selective whole-row reuse was faster than selective module reuse.\",\"evidence_refs\":[\"evidence/extensions/v1/supplemental/research/REFERENCE_EVIDENCE.json\",\"evidence/extensions/v1/supplemental/research/README.md\"],\"verification_method\":\"Run python3 verification/verify_public_evidence_extension_v1.py from the repository root. Checks the bounded retained research record; a controlled witness may replay the archived reference procedure and recompute recorded benchmark arithmetic.\",\"disclosure_ceiling\":\"Same-project reference oracle and overlapping scope counts; no independent external or native qualification, no fresh timing benchmark, no general performance, equal-byte memory or energy claim. Native cross-owner currentness, reconstruction and authority remain withheld.\",\"as_of_date\":\"2026-11-27\",\"verification_class\":\"BOUNDED_REFERENCE_RESEARCH_RECORDED_REPLAY\",\"record_fields\":[\"/proposition\",\"/conditions\",\"/verification\",\"/benchmark\",\"/native\"]}]")}
EXPECTED_OPS.update(dict.fromkeys(SUPPLEMENTAL_FILES,"ADD"))
SUPPLEMENTAL_ROOT = EXT+"supplemental/"

class ValidationError(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise ValidationError(message)

def exact_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result

def safe_file(root, name):
    require(isinstance(name, str) and name and "\\" not in name, "unsafe path")
    rel = PurePosixPath(name)
    require(not rel.is_absolute() and rel.as_posix() == name and not any(x in ("", ".", "..", ".git") for x in rel.parts), "unsafe path")
    path = root
    for part in rel.parts:
        path = path / part
        require(not path.is_symlink(), "symlink in evidence path")
    require(path.is_file() and path.resolve().is_relative_to(root.resolve()), "missing/unsafe file: " + name)
    return path

def load(root, name):
    data = json.loads(safe_file(root, name).read_text(encoding="utf-8-sig"), object_pairs_hook=exact_object)
    require(isinstance(data, dict), "expected JSON object: " + name)
    return data

def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def unique(items, key, expected, label):
    require(isinstance(items, list) and all(isinstance(x, dict) for x in items), label + " invalid list")
    keys = [x.get(key) for x in items]
    require(all(isinstance(x, str) for x in keys), label + " invalid ID")
    require(len(keys) == len(set(keys)), "duplicate " + label)
    require(set(keys) == set(expected), label + " set mismatch")
    return dict(zip(keys, items))

def no_effect(data):
    require(data.get("effects") == dict.fromkeys(("runtime","authority","standing","deployment","release"), "NONE"), "effect boundary mismatch")


def record_pointer(data,pointer):
    require(isinstance(pointer,str) and pointer.startswith("/"),"invalid record field reference")
    current=data
    for key in pointer[1:].split("/"):
        if isinstance(current,list):
            require(key.isdigit() and int(key)<len(current),"unresolved record field")
            current=current[int(key)]
        else:
            require(isinstance(current,dict) and key in current,"unresolved record field")
            current=current[key]
    return current

def validate_supplemental(root,all_claims,paths):
    for path,digest in SUPPLEMENTAL_FILES.items():
        require(git_blob(safe_file(root,path))==digest,"supplemental qualified blob mismatch: "+path)
    for cid,expected in SUPPLEMENTAL_CLAIMS.items():
        claim=all_claims[cid]
        for ref in claim.get("evidence_refs",[]):
            safe_file(root,ref)
            require(ref in paths or ref in EXPECTED_DEPS,"unbound supplemental reference")
        require(claim==expected,"supplemental claim boundary mismatch: "+cid)
        record=load(root,claim["evidence_refs"][0])
        for pointer in claim["record_fields"]:
            record_pointer(record,pointer)
    a=load(root,SUPPLEMENTAL_ROOT+"ai-os-runtime/OPERATIONAL_METRICS.json")
    by_id=unique(a["metrics"],"id",set(EXPECTED_METRICS)-{"LM_R028_RELEASE_ARTIFACT_IDENTITY"},"supplemental metric ID")
    dims=a["range_dimensions"]
    require(set(dims)=={"bind_state","clarity","continuity","density","depth"} and all(type(v["pass"]) is bool and v["pass"]==(v["score"]>=v["required_min"]) for v in dims.values()),"packet threshold mismatch")
    count=sum(v["score"]>=v["required_min"] for v in dims.values())
    require((count,len(dims))==(by_id["CURRENT_RANGE_THRESHOLD_SATISFACTION"]["numerator"],by_id["CURRENT_RANGE_THRESHOLD_SATISFACTION"]["denominator"])==(5,5),"packet threshold count mismatch")
    stages=a["proof_stages"]
    require(len(stages)==len({v["stage"] for v in stages})==6,"packet stage set mismatch")
    require((sum(v["status"]=="valid" for v in stages),len(stages))==(by_id["CURRENT_PROOF_STAGE_CLOSURE"]["numerator"],by_id["CURRENT_PROOF_STAGE_CLOSURE"]["denominator"])==(6,6),"packet stage count mismatch")
    require(a["range_bounded_floor"] is True and a["range_strong_floor"] is False,"packet floor boundary mismatch")
    lm=load(root,SUPPLEMENTAL_ROOT+"language-model/MACHINE_QUALIFICATION.json")
    q=lm["qualification"]; checks=q["provider_check_population"]
    require(checks["success"]+checks["applicability_skipped"]+checks["failed"]+checks["pending"]==checks["terminal"]==64 and q["overlap"]=="REPEATED_FULL_RUNS_AND_SUBSETS_NOT_ADDITIVE" and lm["formal_maturity"]=="NOT_ESTABLISHED","machine record boundary mismatch")
    r=load(root,SUPPLEMENTAL_ROOT+"research/REFERENCE_EVIDENCE.json")
    require(r["native"]=="WITHHOLD" and r["verification"]["external_reproduction"]=="NOT_ESTABLISHED" and r["benchmark"]["row_selective_faster_workloads"]==r["benchmark"]["workloads"]==6 and r["benchmark"]["equal_byte_memory"] is False,"reference research boundary mismatch")
    return {"supplemental_files":len(SUPPLEMENTAL_FILES),"supplemental_claims":len(SUPPLEMENTAL_CLAIMS),"later_runtime_metrics":len(by_id),"packet_thresholds_recomputed":count,"packet_recorded_stages_counted":len(stages)}

def validate_extension(root=ROOT):
    root = Path(root).resolve()
    m = load(root, EXT + "EXTENSION_MANIFEST.json")
    require(m.get("schema") == "EHCO_PUBLIC_EVIDENCE_EXTENSION_MANIFEST_V1" and m.get("extension_id") == EXT_ID, "manifest identity mismatch")
    require(m.get("status") == "PUBLIC_CANDIDATE_NOT_ACCEPTED" and m.get("publication_acceptance") == "NOT_ESTABLISHED", "unqualified publication status")
    require(m.get("staging_base_public_main_revision") == BASE and m.get("accepted_public_baseline", {}).get("accepted_revision") == ACCEPTED_BASE, "baseline binding mismatch")
    require(m.get("extension_verifier") == "verification/verify_public_evidence_extension_v1.py", "verifier route mismatch")
    require(m.get("file_count") == len(EXPECTED_OPS), "manifest count mismatch")
    require(m.get("metric_count") == len(EXPECTED_METRICS), "manifest metric count mismatch")
    require(m.get("supplemental_file_count")==len(SUPPLEMENTAL_FILES) and m.get("supplemental_claim_count")==len(SUPPLEMENTAL_CLAIMS) and m.get("supplemental_metric_count")==8,"supplemental manifest count mismatch")
    require(set(m.get("first_wave_technologies", [])) == {"EHCO AI-OS","EHCO Language Model","EHCO Range Reactor"}, "technology set mismatch")
    require(m.get("claim_registry_relationship")=="ADDITIVE_EXTENSION_CLAIMS_NOT_A_REPLACEMENT_OF_ACCEPTED_BASELINE","manifest claim discovery mismatch")
    no_effect(m)
    entries = unique(m.get("files"), "path", EXPECTED_OPS, "manifest path")
    paths = set(EXPECTED_OPS) | {EXT + "EXTENSION_MANIFEST.json"}
    for path, item in entries.items():
        require(item.get("operation") == EXPECTED_OPS[path], "operation mismatch: " + path)
        require(git_blob(safe_file(root,path)) == item.get("git_blob_sha"), "manifest blob mismatch: " + path)
    for scope in SCOPED:
        present = set()
        for f in (root/scope).rglob("*"):
            require(not f.is_symlink(), "symlink in extension")
            if f.is_file():
                present.add(f.relative_to(root).as_posix())
        require(present == {p for p in paths if p.startswith(scope+"/")}, "unexpected/missing extension path: " + scope)
    dependencies = unique(m.get("public_dependencies"), "path", EXPECTED_DEPS, "dependency path")
    for path, item in dependencies.items():
        require(item.get("git_blob_sha") == EXPECTED_DEPS[path] == git_blob(safe_file(root,path)), "dependency blob mismatch: " + path)
    for path in sorted(paths):
        require(not _scan_bytes(safe_file(root,path).read_bytes(), path), "disclosure violation: " + path)
    data = load(root, METRICS)
    require(data.get("extension_id") == EXT_ID and data.get("as_of_date") == AS_OF, "metric record identity/date mismatch")
    no_effect(data)
    by_metric = unique(data.get("metrics"), "metric_id", EXPECTED_METRICS, "metric ID")
    ids = data.get("evidence_identities", {})
    bindings = data.get("source_binding_identities", {})
    require(isinstance(ids,dict) and isinstance(bindings,dict) and not set(ids)&set(bindings), "evidence identity mapping invalid")
    for mid, item in by_metric.items():
        require([item.get(k) for k in ("numerator","denominator","result")] == EXPECTED_METRICS[mid], "metric value mismatch: " + mid)
        require(type(item.get("numerator")) is int and type(item.get("denominator")) is int,"metric count type mismatch")
        require(item.get("as_of_date") == AS_OF and item.get("verification_class") == "PUBLIC_RECORD_CONSISTENCY", "metric class/date mismatch")
        bases = item.get("evidence_basis")
        require(isinstance(bases,list) and bases and all(isinstance(b,str) for b in bases) and len(set(bases)) == len(bases) and all(b in ids or b in bindings for b in bases), "unresolved metric evidence basis: " + mid)
    declared = ids.get("declared_release_archive_sha256", {})
    observed = ids.get("lm_r028_archive", {})
    require(declared.get("identity_class") == "DECLARED_HISTORICAL_RELEASE_ARCHIVE_DIGEST" and declared.get("as_of_date")==AS_OF, "archive declaration metadata mismatch")
    require(isinstance(declared.get("sha256"),str) and re.fullmatch(r"[a-f0-9]{64}",declared["sha256"]) and declared["sha256"] == observed.get("sha256"), "declared/observed archive digest mismatch")
    claim_data = load(root, EXT+"CLAIMS.json")
    require(claim_data.get("schema") == "EHCO_PUBLIC_EVIDENCE_EXTENSION_CLAIMS_V1" and claim_data.get("extension_id")==EXT_ID, "claim registry identity mismatch")
    require(claim_data.get("status")=="PUBLIC_CANDIDATE_NOT_ACCEPTED" and claim_data.get("baseline_claim_registry")==BASE_REGISTRY, "claim registry boundary mismatch")
    require(claim_data.get("registry_relationship")=="ADDITIVE_EXTENSION_CLAIMS_NOT_A_REPLACEMENT_OF_ACCEPTED_BASELINE", "claim discovery boundary mismatch")
    no_effect(claim_data)
    baseline = load(root,BASE_REGISTRY)
    baseline_ids = [c.get("claim_id") for c in baseline.get("claims",[])]
    require(claim_data.get("supplemental_claim_count")==len(SUPPLEMENTAL_CLAIMS),"supplemental claim count mismatch")
    all_claims = unique(claim_data.get("claims"), "claim_id", set(EXPECTED_CLAIMS)|set(SUPPLEMENTAL_CLAIMS), "claim ID")
    require(not set(all_claims)&set(baseline_ids), "extension claim collides with baseline")
    by_claim={k:all_claims[k] for k in EXPECTED_CLAIMS}
    covered = []
    for cid,item in by_claim.items():
        require(item.get("as_of_date")==AS_OF and item.get("verification_class")=="PUBLIC_RECORD_CONSISTENCY", "claim class/date mismatch")
        refs=item.get("evidence_refs")
        require(isinstance(refs,list) and refs, "missing claim references")
        for ref in refs:
            safe_file(root,ref)
            require(ref in paths or ref in EXPECTED_DEPS, "unbound claim reference")
        require(item.get("metric_ids")==EXPECTED_CLAIMS[cid]["metric_ids"] and all(x in by_metric for x in item["metric_ids"]), "claim metric mapping mismatch")
        require(refs == EXPECTED_CLAIMS[cid]["evidence_refs"], "claim reference mismatch")
        require(item.get("public_statement")==EXPECTED_CLAIMS[cid]["public_statement"] and item.get("disclosure_ceiling")==EXPECTED_CLAIMS[cid]["disclosure_ceiling"], "claim wording/ceiling mismatch")
        covered.extend(item["metric_ids"])
    require(sorted(covered)==sorted(by_metric), "metric claim coverage mismatch")
    aios=load(root,CARD+"EHCO_AI_OS.json")
    lm=load(root,CARD+"EHCO_LANGUAGE_MODEL.json")
    rr=load(root,CARD+"EHCO_RANGE_REACTOR.json")
    for name,card in (("EHCO_AI_OS",aios),("EHCO_LANGUAGE_MODEL",lm),("EHCO_RANGE_REACTOR",rr)):
        require(card.get("technology_id")==name and card.get("verification_class")=="PUBLIC_RECORD_CONSISTENCY" and card.get("as_of_basis"), "card identity/date/class mismatch")
        refs=card.get("public_evidence_refs")
        require(isinstance(refs,list) and refs and len(refs)==len(set(refs)), "invalid card refs")
        for ref in refs:
            safe_file(root,ref)
            require(ref in paths or ref in EXPECTED_DEPS,"unbound card reference")
    require(aios.get("key_public_metrics")==[mid+"="+by_metric[mid]["result"] for mid in EXPECTED_METRICS if mid!="LM_R028_RELEASE_ARTIFACT_IDENTITY"], "AI-OS card metric mismatch")
    snap=load(root,"language-model/evidence/public-test-snapshot-v1/MANIFEST.json")
    require(lm.get("key_public_metrics")==[f"PUBLIC_TEST_SNAPSHOT={snap['fixture_count']} fixture artifacts / {snap['case_count']} explicit test cases (expected dispositions)","LM_R028_RELEASE_ARTIFACT_IDENTITY="+by_metric["LM_R028_RELEASE_ARTIFACT_IDENTITY"]["result"]], "LM card metric mismatch")
    result=load(root,"range-reactor/evidence/operational-closure-v1/PUBLIC_RESULT.json")
    b=result["benchmark"]
    s=result["semantic_closure"]
    require(rr.get("key_public_metrics")==[
        f"WALL_CLOCK_IMPROVEMENT={b['wall_clock_speedup_x']}x",
        f"CPU_TIME_IMPROVEMENT={b['cpu_time_speedup_x']}x",
        f"PYTHON_PEAK_ALLOCATION_REDUCTION={b['memory_reduction_percent']}%",
        f"STATE_WORK_REDUCTION={b['state_work_reduction_percent']}%",
        f"TRANSITION_WORK_REDUCTION={b['transition_work_reduction_percent']}%",
        f"HISTORIES_PRESERVED={b['literal_histories']}/{b['reduced_histories']}",
        f"SEMANTIC_CLOSURE={s['selected_tests_passed']}/{s['selected_tests_passed']+s['selected_tests_failed']}"], "RR card metric mismatch")
    supplemental=validate_supplemental(root,all_claims,paths)
    return {"manifest_files":len(entries),"dependencies":len(dependencies),"claims":len(all_claims),"historical_claims":len(by_claim),"metrics":len(by_metric),"cards":3,**supplemental}

def run_script(path,*args):
    proc=subprocess.run([sys.executable,"-B",str(safe_file(ROOT,path)),*args],cwd=ROOT)
    require(proc.returncode==0,"validator failed: "+path)

def main():
    try:
        run_script("verification/verify_all_public.py")
        receipt=validate_extension()
        run_script("verification/validate_public_metrics_v1.py")
        run_script("verification/validate_public_technology_proof_v1.py")
        run_script(SUPPLEMENTAL_ROOT+"range-reactor/verify_recomputation.py","--public-result",str(safe_file(ROOT,"range-reactor/evidence/operational-closure-v1/PUBLIC_RESULT.json")))
        print("PASS PUBLIC EVIDENCE EXTENSION V1 RECORD CONSISTENCY "+json.dumps(receipt,sort_keys=True))
        return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print("FAIL PUBLIC EVIDENCE EXTENSION V1: "+str(exc),file=sys.stderr)
        return 1

if __name__=="__main__":
    raise SystemExit(main())
