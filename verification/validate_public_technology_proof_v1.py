#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CARD_ROOT=ROOT/"evidence"/"technology-proof"/"v1"
METRICS=ROOT/"evidence"/"metrics"/"v1"/"METRICS.json"

EXPECTED={
    "EHCO_AI_OS":"EHCO AI-OS",
    "EHCO_LANGUAGE_MODEL":"EHCO Language Model",
    "EHCO_RANGE_REACTOR":"EHCO Range Reactor",
}
ERRORS=[]

def check(cond: bool,msg: str)->None:
    if not cond:
        ERRORS.append(msg)

def main()->int:
    check(METRICS.is_file(),"metrics file missing")
    metric_ids=set()
    if METRICS.is_file():
        metric_ids={m.get("metric_id") for m in json.loads(METRICS.read_text(encoding="utf-8-sig")).get("metrics",[])}

    for tid,name in EXPECTED.items():
        path=CARD_ROOT/f"{tid}.json"
        check(path.is_file(),f"card missing: {tid}")
        if not path.is_file():
            continue
        raw=path.read_text(encoding="utf-8-sig")
        data=json.loads(raw)
        check(data.get("schema")=="EHCO_PUBLIC_TECHNOLOGY_PROOF_CARD_V1",f"schema mismatch: {tid}")
        check(data.get("technology_id")==tid,f"technology id mismatch: {tid}")
        check(data.get("technology_name")==name,f"technology name mismatch: {tid}")
        for field in (
            "technology_class","function_summary","build_statement","demonstrated_capabilities",
            "key_public_metrics","deployment_or_application_adaptability","public_evidence_refs",
            "public_verification_method","claim_boundary","as_of_basis"
        ):
            check(bool(data.get(field)),f"missing {field}: {tid}")

        for ref in data.get("public_evidence_refs",[]):
            target=ROOT/ref
            check(target.exists(),f"missing public evidence ref {tid}: {ref}")

    aios=json.loads((CARD_ROOT/"EHCO_AI_OS.json").read_text(encoding="utf-8-sig")) if (CARD_ROOT/"EHCO_AI_OS.json").is_file() else {}
    lm=json.loads((CARD_ROOT/"EHCO_LANGUAGE_MODEL.json").read_text(encoding="utf-8-sig")) if (CARD_ROOT/"EHCO_LANGUAGE_MODEL.json").is_file() else {}
    rr=json.loads((CARD_ROOT/"EHCO_RANGE_REACTOR.json").read_text(encoding="utf-8-sig")) if (CARD_ROOT/"EHCO_RANGE_REACTOR.json").is_file() else {}

    aios_metrics="\n".join(aios.get("key_public_metrics",[]))
    for required in ["7/7","585/585","396/396","5/5","6/6","MATCH"]:
        check(required in aios_metrics,f"AI-OS card missing metric token: {required}")

    lm_metrics="\n".join(lm.get("key_public_metrics",[]))
    check("62 explicit test cases" in lm_metrics,"LM card missing 62-case snapshot")
    check("MATCH" in lm_metrics,"LM card missing R028 identity result")

    rr_metrics="\n".join(rr.get("key_public_metrics",[]))
    for required in ["14.304307x","14.208722x","96.729688%","720/720","82/82"]:
        check(required in rr_metrics,f"Range Reactor card missing metric token: {required}")

    if ERRORS:
        print(f"EHCO public technology proof v1: FAIL ({len(ERRORS)} errors)")
        for e in ERRORS:
            print("-",e)
        return 1

    print("EHCO public technology proof v1: PASS")
    print("technology_cards=3")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
