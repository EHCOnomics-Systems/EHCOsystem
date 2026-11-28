#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "evidence" / "metrics" / "v1" / "METRICS.json"

EXPECTED_METRICS = {
    "AIOS_RUNTIME_SOURCE_BINDING_CLOSURE": (7, 7, "7/7"),
    "AUDIT_CHAIN_EVENT_HASH_VALIDITY": (585, 585, "585/585"),
    "AUDIT_CHAIN_PREVIOUS_LINK_VALIDITY": (585, 585, "585/585"),
    "RUNTIME_SEAL_REFERENCE_COVERAGE": (585, 585, "585/585"),
    "AUDIT_CHAIN_HEAD_RECONCILIATION": (1, 1, "MATCH"),
    "SESSION_CONTINUITY_RECONCILIATION": (396, 396, "396/396"),
    "CURRENT_RANGE_THRESHOLD_SATISFACTION": (5, 5, "5/5"),
    "CURRENT_PROOF_STAGE_CLOSURE": (6, 6, "6/6"),
    "LM_R028_RELEASE_ARTIFACT_IDENTITY": (1, 1, "MATCH"),
}

EXPECTED_IDENTITIES = {
    "runtime_last_packet": (215441, "c578eb4129b7dc5c0ff9a75146a4f8640de93ade16e48edcb23b390bfa2b25f4"),
    "runtime_audit_events": (236635, "96e0e270efa8dae86d253ce8a5c9b0095604991f788dfd142aa4763b425b3f8f"),
    "runtime_audit_head": (64, "4c86fdab80481d642c7e22505d89a496b6fd60f97108ac685eb417f924f8354c"),
    "runtime_seal": (2774, "bfba79a990484213b659aa89e7b4552738dd9661f2112c26cced9e9991662cb4"),
    "continuity_store": (344064, "5e0c797d313e800e029cdd0c8b7100f38bae933970c10ba1d0b1dfd404ec5bbd"),
    "lm_r028_archive": (259115008, "236b5d5462b6bd2698b8c390930b31ad91c7164493e4169cddc35dbce784e915"),
}

EXPECTED_SOURCE_REVISION = "9dd9de49e0adf1a40b339fe52f1890f383b552c0"
EXPECTED_BINDING_HASHES = {
    "bc5808958df3a0316eb0d1a3c880408439a0e69b139b46956368b4925e5f6549",
    "11d8023fb127f621ac64076aed9d4bc32edcc0fdc7ea14887d9dac5428543b8e",
    "8f5fd7951dcd48a4c7acabc3b784623bc7b6e6d712822394a3399379376b91d6",
    "5582b1a8986fbcd087b7664c97f9a9db0022ed272db6e1c9bfa438c4f3937965",
    "8273d12029be3b44595f92540567f0a90da45a713d647c04b806f91f7a191fa2",
    "91aa3deb3bffe61d8342fa4e75af425a8b155fadde9bcc89e9d74cdf5cf1525e",
    "a9e26d9cc91044b1d33d23e07bbc07552756edfc28512fcb12a0fde58819716b",
}

ERRORS=[]

def check(cond: bool, msg: str) -> None:
    if not cond:
        ERRORS.append(msg)

def main() -> int:
    check(METRICS.is_file(), "metrics file missing")
    if not METRICS.is_file():
        return 1

    raw=METRICS.read_text(encoding="utf-8-sig")
    try:
        data=json.loads(raw)
    except Exception as exc:
        print(f"FAIL invalid JSON: {exc}", file=sys.stderr)
        return 1

    check(data.get("schema")=="EHCO_PUBLIC_METRICS_V1","schema mismatch")
    check(data.get("extension_id")=="EHCO-PUBLIC-EVIDENCE-EXTENSION-V1","extension id mismatch")
    check(data.get("status") in {"PUBLIC_CANDIDATE_NOT_ACCEPTED","ACCEPTED_PUBLIC_EXTENSION"},"status invalid")
    check(data.get("evidence_class")=="PUBLIC_SAFE_PROJECTION_OF_ACCEPTED_TECHNICAL_METRICS","evidence class mismatch")

    effects=data.get("effects",{})
    for key in ("runtime","authority","standing","deployment","release"):
        check(effects.get(key)=="NONE",f"effect must be NONE: {key}")

    ids=data.get("evidence_identities",{})
    for key,(size,sha) in EXPECTED_IDENTITIES.items():
        obj=ids.get(key,{})
        check(obj.get("bytes")==size,f"identity bytes mismatch: {key}")
        check(obj.get("sha256")==sha,f"identity sha256 mismatch: {key}")

    declared = ids.get("declared_release_archive_sha256", {})
    observed = ids.get("lm_r028_archive", {})
    check(declared.get("sha256") == observed.get("sha256") == EXPECTED_IDENTITIES["lm_r028_archive"][1], "declared/observed R028 digest mismatch")
    check(declared.get("identity_class") == "DECLARED_HISTORICAL_RELEASE_ARCHIVE_DIGEST", "R028 declaration class mismatch")
    check(declared.get("as_of_date") == "2026-10-06", "R028 declaration date mismatch")

    binding=(data.get("source_binding_identities") or {}).get("aios_runtime_binding",{})
    check(binding.get("accepted_source_revision_id")==EXPECTED_SOURCE_REVISION,"AI-OS source revision mismatch")
    check(binding.get("declared_binding_count")==7,"AI-OS declared binding count mismatch")
    check(binding.get("matched_binding_count")==7,"AI-OS matched binding count mismatch")
    check(set(binding.get("implementation_sha256",[]))==EXPECTED_BINDING_HASHES,"AI-OS binding hash set mismatch")

    metrics=data.get("metrics",[])
    by_id={m.get("metric_id"):m for m in metrics if isinstance(m,dict)}
    check(len(metrics)==len(by_id)==len(EXPECTED_METRICS),"duplicate or missing metric ids")
    check(set(by_id)==set(EXPECTED_METRICS),f"metric id set mismatch: {sorted(by_id)}")

    for mid,(num,den,result) in EXPECTED_METRICS.items():
        m=by_id.get(mid,{})
        check(m.get("numerator")==num,f"numerator mismatch: {mid}")
        check(m.get("denominator")==den,f"denominator mismatch: {mid}")
        check(m.get("result")==result,f"result mismatch: {mid}")
        check(m.get("verification_state")=="ESTABLISHED_BOUNDED",f"verification state mismatch: {mid}")
        check(m.get("as_of_date")=="2026-10-06","metric date mismatch: "+mid)
        check(m.get("verification_class")=="PUBLIC_RECORD_CONSISTENCY","metric verification class mismatch: "+mid)
        check(bool(m.get("public_statement")),f"public statement missing: {mid}")
        check(bool(m.get("proof_ceiling")),f"proof ceiling missing: {mid}")
        check(bool(m.get("evidence_basis")),f"evidence basis missing: {mid}")

    if ERRORS:
        print(f"EHCO public metrics v1: FAIL ({len(ERRORS)} errors)")
        for e in ERRORS:
            print("-",e)
        return 1

    print("EHCO public metrics v1: PASS")
    print("metrics=9")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
