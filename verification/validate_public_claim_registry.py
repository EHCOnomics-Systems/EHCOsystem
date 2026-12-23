#!/usr/bin/env python3
"""Validate canonical public claims and resting-state presentation boundaries."""
from __future__ import annotations
import json
import hashlib
from pathlib import Path

from public_disclosure_policy import find_disclosure_violations, run_synthetic_policy_self_test

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "assurance" / "PUBLIC-CLAIM-REGISTRY.json"
EXPECTED_PACKET_SHA256 = "7F80C27D085AE871A00AED412C6F20EA9A76CB0677C93AEBA381CD1FD70EC8E5"
RUNTIME_OWNER = "INSTANTIATED_EHCO_RUNTIME"
ERRORS: list[str] = []
CHECKS = 0


def checked(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        ERRORS.append(message)


def read(relative: str) -> str:
    path = ROOT / relative
    checked(path.is_file(), f"Required public file missing: {relative}")
    return path.read_text(encoding="utf-8-sig") if path.is_file() else ""


def validate_dated_evidence_supplements(registry: dict) -> None:
    """Bind selected dated public projections without rerunning the original workloads."""
    expected = {
        'RR-COMPLEXITY-20261214': ('range-reactor/evidence/complexity-v1', 'EHCO_RR_PUBLIC_COMPLEXITY_RESULT_V1', '2026-12-14'),
        'RUNTIME-PERFORMANCE-20261214': ('evidence/runtime/operational-performance/v1', 'EHCO_RUNTIME_PUBLIC_OPERATIONAL_PERFORMANCE_V1', '2026-12-14'),
        'LM-R036-MACHINE-20261021': ('language-model/evidence/machine-qualification-v1', 'EHCO_LM_PUBLIC_MACHINE_QUALIFICATION_SUPPLEMENT_V1', '2026-10-21'),
        'DEVELOPMENT-CONTROL-20261128': ('evidence/research/development-control/v1', 'EHCO_DEVELOPMENT_CONTROL_PUBLIC_QUALIFICATION_SUPPLEMENT_V1', '2026-11-28'),
        'GOVERNANCE-CONTINUITY-20261222': ('evidence/runtime/governance-continuity/v1', 'EHCO_ISOLATED_GOVERNANCE_CONTINUITY_V1', '2026-12-22'),
        'RECURSION-HISTORY-20261221': ('evidence/research/recursion-history/v1', 'EHCO_RECURSION_HISTORY_OFFLINE_EXAMPLE_V1', '2026-12-21'),
        'ESTATE-QUALIFICATION-20261219': ('evidence/estate/qualification-v1', 'EHCO_ESTATE_PUBLIC_QUALIFICATION_SUPPLEMENT_V1', '2026-12-19'),
    }
    supplements = registry.get("dated_evidence_supplements", [])
    if not isinstance(supplements, list) or not all(isinstance(s, dict) for s in supplements):
        checked(False, "Dated evidence supplement list invalid")
        return
    checked(len(supplements) == len(expected), "Dated evidence supplement count mismatch")
    checked({s.get("supplement_id") for s in supplements} == set(expected), "Dated evidence supplement identity set mismatch")
    for supplement in supplements:
        identity = supplement.get("supplement_id")
        if identity not in expected:
            continue
        directory, schema, date = expected[identity]
        checked(supplement.get("evidence_date") == date, f"Supplement evidence date mismatch: {identity}")
        checked(supplement.get("record_schema") == schema, f"Supplement schema binding mismatch: {identity}")
        checked(bool(supplement.get("public_statement")) and bool(supplement.get("evidence_class")), f"Supplement proposition or class missing: {identity}")
        paths = {f"{directory}/README.md", f"{directory}/PUBLIC_RESULT.json"}
        if identity == "RECURSION-HISTORY-20261221":
            paths = {f"{directory}/{name}" for name in ("README.md", "check.py", "index.html")}
            checked(supplement.get("evidence_class") == "ISOLATED_REPLAY_AND_RUNTIME_OBSERVATIONS", "Recursion evidence class mismatch")
            checked("research/recursion-history/v1/README.md" in read("evidence/README.md"), "Missing recursion history link")
        if identity == "GOVERNANCE-CONTINUITY-20261222":
            paths = {f"{directory}/{name}" for name in ("README.md", "PUBLIC_RESULT.json", "check.py", "elapsed.jsonl")}
            checked(supplement.get("evidence_class") == "BOUNDED_ISOLATED_COMPONENT_STUDY", "Governance continuity evidence class mismatch")
            for route in ("evidence/README.md", "runtime/README.md", "assurance/ECOSYSTEM-CLAIM-EVIDENCE-MATRIX.md"):
                checked("runtime/governance-continuity/v1/README.md" in read(route), f"Missing governance continuity link: {route}")
        artifacts = supplement.get("artifacts", [])
        if not isinstance(artifacts, list) or not all(isinstance(a, dict) for a in artifacts):
            checked(False, f"Supplement artifact list invalid: {identity}")
            continue
        checked(len(artifacts) == len(paths) and {a.get("path") for a in artifacts} == paths, f"Supplement artifact set mismatch: {identity}")
        for artifact in artifacts:
            relative = artifact.get("path")
            if relative not in paths:
                continue
            target = ROOT / relative
            checked(target.is_file(), f"Supplement artifact missing: {relative}")
            if not target.is_file():
                continue
            data = target.read_bytes()
            checked(hashlib.sha256(data).hexdigest() == artifact.get("sha256"), f"Supplement byte identity mismatch: {relative}")
            try:
                decoded = data.decode("utf-8")
                checked(not find_disclosure_violations(decoded, relative), f"Protected content in supplement: {relative}")
                if relative.endswith(".json"):
                    record = json.loads(decoded)
                    checked(record.get("schema") == schema, f"Supplement result schema mismatch: {relative}")
                    if identity != "GOVERNANCE-CONTINUITY-20261222":
                        checked(record.get("status") == "SELECTED_EVIDENCE_PROJECTION", f"Supplement evidence classification mismatch: {relative}")
                    if identity == "GOVERNANCE-CONTINUITY-20261222":
                        study = record.get("study", {})
                        measured = record.get("measurements", {})
                        derived = record.get("derived", {})
                        checked(record.get("evidence_class") == "BOUNDED_ISOLATED_COMPONENT_STUDY", "Governance continuity result evidence class mismatch")
                        checked(study.get("date_start_atlantic") == "2026-12-20" and study.get("date_end_atlantic") == date, "Governance continuity date range mismatch")
                        checked(measured.get("scheduled_samples") == measured.get("successful_samples") == 2881 and measured.get("completed") is True, "Governance continuity sample/completion mismatch")
                        checked(all(measured.get(k) == 0 for k in ("failed_samples", "missed_samples", "duplicate_samples", "interruption_records", "retained_error_log_bytes")), "Governance continuity retained adverse-count mismatch")
                        checked(derived.get("successful_component_scenarios") == 8643 and derived.get("satisfied_expected_conditions") == 20167, "Governance continuity derived count mismatch")
                        checked(record.get("record", {}).get("sha256") == next((a.get("sha256") for a in artifacts if a.get("path") == f"{directory}/elapsed.jsonl"), None), "Governance continuity record hash binding mismatch")
                    elif identity in ("RR-COMPLEXITY-20261214", "RUNTIME-PERFORMANCE-20261214"):
                        provenance = record.get("provenance", {})
                        checked(provenance.get("measurement_date") == date, f"Supplement measurement date mismatch: {relative}")
                        checked(provenance.get("subsequent_owner_decision", {}).get("status") == "OWNER_ACCEPTED_BOUNDED_CLOSEOUT", f"Supplement bounded acceptance mismatch: {relative}")
                    elif identity == "ESTATE-QUALIFICATION-20261219":
                        checked(record.get("coverage_cutoff_date") == date, f"Estate supplement cutoff mismatch: {relative}")
                        checked(record.get("evidence_class") == "MIXED_BOUNDED_RETAINED_ESTATE_EVIDENCE", f"Estate supplement evidence class mismatch: {relative}")
                    else:
                        checked(record.get("qualification_date") == date, f"Supplement qualification date mismatch: {relative}")
                        checked(record.get("source_acceptance") == "OWNER_SOURCE_ACCEPTED_AND_MERGED", f"Supplement source acceptance mismatch: {relative}")
            except (UnicodeDecodeError, ValueError, AttributeError) as exc:
                checked(False, f"Supplement record invalid: {relative}: {type(exc).__name__}")


def main() -> int:
    try:
        run_synthetic_policy_self_test()
        checked(True, "Public disclosure policy synthetic self-test failed")
    except AssertionError as exc:
        checked(False, f"Public disclosure policy synthetic self-test failed: {exc}")

    checked(REGISTRY.is_file(), "Canonical public claim registry missing")
    try:
        registry = json.loads(REGISTRY.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        ERRORS.append(f"Claim registry parse failure: {exc}")
        registry = {}

    checked(registry.get("schema") == "ehco.public.claim-registry.v1", "Claim registry schema mismatch")
    checked(registry.get("registry_version") == "1.4.0", "Claim registry version mismatch")
    checked(registry.get("published") == "2026-09-01", "Claim registry publication date mismatch")
    checked(registry.get("source_review_date") == "2026-09-01", "Claim registry source-review date mismatch")

    standing = registry.get("standing_interpretation", {})
    checked(standing.get("accepted_standing") == "52/53", "Standing interpretation mismatch")
    checked("numerical Runtime standing corridor" in str(standing.get("public_meaning", "")), "Standing interpretation is not bounded as a Runtime standing corridor")

    current = registry.get("current_runtime_evidence", {})
    expected_current = {
        "front_door": "runtime/README.md",
        "packet_index": "evidence/runtime/full-flex/v1/README.md",
        "public_safe_record": "evidence/runtime/full-flex/v1/PUBLIC_SAFE_RECORD.json",
        "packet_schema": "EHCO_FULL_FLEX_PUBLIC_PACKET_V1",
        "packet_sha256": EXPECTED_PACKET_SHA256,
        "runtime_maturity": "REALIZED / COMPLETE_IN_ACCEPTED_SCOPE",
        "accepted_standing": "52/53",
        "runtime_authority_and_state_owner": RUNTIME_OWNER,
        "docker_portability": "PRIMARY_ACCESSIBLE_RUNTIME_PROJECTION",
        "public_custody": "ACCEPTED_PACKET_HASH_AND_RECEIPT_WITH_PUBLIC_SAFE_RECORD",
        "raw_packet_publication": "WITHHELD_FROM_CURRENT_PUBLIC_TREE_TO_PROTECT_INTERNAL_SOURCE_ROUTING_METADATA",
    }
    for key, value in expected_current.items():
        checked(current.get(key) == value, f"Runtime evidence registry mismatch: {key}")
    checked(current.get("field_semantics") == "MACHINE_READABLE_SELECTED_ACCEPTED_PUBLIC_RUNTIME_EVIDENCE_IDENTITY", "Runtime evidence field semantics mismatch")
    checked("does not assert live Runtime-state currentness" in str(current.get("precedence_semantics", "")), "Machine currentness token is not bounded from live Runtime-state meaning")

    claims = registry.get("claims", [])
    checked(isinstance(claims, list), "Claim registry claims must be a list")
    by_id = {item.get("claim_id"): item for item in claims if isinstance(item, dict)}
    required_claims = {
        "AIOS-RUNTIME-REALIZED": "realized Tier One Runtime",
        "AIOS-COMPLETE-ACCEPTED-SCOPE": "REALIZED / COMPLETE_IN_ACCEPTED_SCOPE",
        "AIOS-PORTABILITY-DEPLOYMENT-READY": "fully containerized, deployment-ready portable delivery form",
        "AIOS-LOCAL-RUNTIME-PROVEN": "self-hosted local Docker Runtime",
        "LM-MATURE-DETERMINISTIC-COMPUTATIONAL-LANGUAGE": "mature deterministic computational-language system",
        "LM-ARTIFACT-RELEASE-STAGING-ESTABLISHED": "governed staging execution and verification established",
        "RR-MATURE": "mature deterministic proof-carrying",
        "RR-MATCHED-AB-COLLAPSE-PERFORMANCE": "14.304307x wall-clock improvement",
        "RR-SEMANTIC-CLOSURE": "82 passed and 0 failed",
    }
    for claim_id, phrase in required_claims.items():
        checked(claim_id in by_id, f"Required public claim missing: {claim_id}")
        if claim_id in by_id:
            item = by_id[claim_id]
            checked(phrase in str(item.get("public_statement", "")), f"Required wording missing for {claim_id}: {phrase}")
            checked(item.get("status") == "ESTABLISHED", f"Claim status mismatch: {claim_id}")
            for field in ["evidence_class", "verification_method", "disclosure_ceiling"]:
                checked(bool(item.get(field)), f"{field} missing: {claim_id}")

    checked(RUNTIME_OWNER in str(by_id.get("AIOS-RUNTIME-REALIZED", {}).get("disclosure_ceiling", "")), "Runtime realized claim does not preserve the owning Runtime authority/state boundary")
    checked("not asserted here" in str(by_id.get("LM-MATURE-DETERMINISTIC-COMPUTATIONAL-LANGUAGE", {}).get("disclosure_ceiling", "")), "Language Model claim does not preserve Runtime-participation nonclaim")

    validate_dated_evidence_supplements(registry)

    public_files = {
        "README.md": read("README.md"),
        "Start Here": read("getting-started/START-HERE.md"),
        "Technology Estate": read("architecture/EHCO-TECHNOLOGY-ESTATE.md"),
        "Language Model": read("language-model/README.md"),
        "LM Demonstration": read("language-model/DETERMINISTIC-CAPABILITY-DEMONSTRATION.md"),
        "Runtime": read("runtime/README.md"),
        "Full Flex": read("evidence/runtime/full-flex/v1/README.md"),
        "Range Reactor": read("range-reactor/README.md"),
        "RR Operational Closure": read("range-reactor/evidence/operational-closure-v1/README.md"),
        "Verification": read("verification/README.md"),
    }

    checked("Instantiated AI" in public_files["README.md"], "Root README does not expose Instantiated AI")
    checked(RUNTIME_OWNER in public_files["README.md"], "Root README does not identify the Runtime authority/state owner")
    checked("DETERMINISTIC-CAPABILITY-DEMONSTRATION.md" in public_files["Language Model"], "Language Model page does not route to deterministic capability demonstration")
    checked("14.304307x" in public_files["Range Reactor"], "Range Reactor page does not expose selected operational result")
    checked("PUBLIC_SAFE_RECORD.json" in public_files["Full Flex"], "Full Flex page does not route to public-safe record")
    checked("verify_all_public.py" in public_files["Verification"], "Verification README does not expose unified validator")

    disclosure_inputs = dict(public_files)
    disclosure_inputs["PUBLIC-CLAIM-REGISTRY.json"] = json.dumps(registry, sort_keys=True)
    for source, text in disclosure_inputs.items():
        violations = find_disclosure_violations(text, source)
        checked(not violations, f"Protected topology detected by public disclosure policy in {source}")

    combined = "\n".join(disclosure_inputs.values())
    lower_combined = combined.lower()
    checked("advanced near-final" not in lower_combined, "Obsolete advanced-near-final wording remains active")
    checked("current selected lifecycle frontier is governed staging" not in lower_combined, "Stale Language Model staging-frontier wording remains active")
    checked("current public evidence projection and synthesis" not in lower_combined, "Residual Full Flex synthesis wording remains active")
    checked("ehco ai-os runtime — current public evidence" not in lower_combined, "Volatile Runtime front-door wording remains active")

    if ERRORS:
        print(f"EHCOsystem public claim-registry validation: FAIL ({len(ERRORS)} errors / {CHECKS} checks)")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print(f"EHCOsystem public claim-registry validation: PASS ({CHECKS} checks) [DURABLE_PUBLIC_SEMANTICS]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
