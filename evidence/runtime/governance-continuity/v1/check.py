#!/usr/bin/env python3
"""Verify the selected retained study record; does not execute EHCO components."""

import argparse
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
import re
import sys

EXPECTED_SHA = "5b07786b652300b5475657eb7c66518d0404b1ab8cfc059ab8bc9ab9b0e15cb7"
EXPECTED_BYTES = 520342
EXPECTED_TERMINAL = "42ab80ff30bcf7f3fcb1511b029a7e4c6e17a50efede41109646ad3fc84b51bb"
EXPECTED_PREFIXES = [
    {"samples": 25, "bytes": 4352,
     "sha256": "7e1cba1c89e7a3db24091e950aaa70a56e26b5581d16a4a6bb49cf4cb2b2d301"},
    {"samples": 1493, "bytes": 269212,
     "sha256": "df1f16834b1b285b8d0b26b6f7bd4151c63ea901fe244f6b4fd7cf2b5194eff8"},
]
SAMPLES = 2881
INTERVAL = 60
DURATION = 172800
LIMIT = 60
SAMPLE_KEYS = {"elapsed", "late", "ok", "previous", "step", "utc"}
COMPLETION_KEYS = {"completed", "hash", "elapsed"}
UTC_FORMAT = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def unique_pairs(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON object key")
    return obj


def reject_constant(value):
    raise ValueError("non-finite JSON constant")


def parse_json(data):
    return json.loads(data, object_pairs_hook=unique_pairs,
                      parse_constant=reject_constant)


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def parse_utc(value):
    require(isinstance(value, str) and UTC_FORMAT.fullmatch(value),
            "invalid recorded UTC format")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def close(a, b, tolerance=1e-6):
    return finite_number(a) and finite_number(b) and abs(a - b) <= tolerance


def validate(log_path, result_path):
    raw = log_path.read_bytes()
    require(raw.isascii() and raw.endswith(b"\n"),
            "record must be ASCII and end in a newline")
    lines = raw.splitlines(keepends=True)
    require(len(lines) == SAMPLES + 1,
            "wrong row count (including exactly one completion row)")
    rows = [parse_json(line) for line in lines]
    previous = None
    first = last = None
    last_elapsed = None
    max_lag = 0.0
    for i, row in enumerate(rows[:-1]):
        require(isinstance(row, dict) and set(row) == SAMPLE_KEYS,
                f"unexpected sample fields at row {i}")
        require(type(row["step"]) is int and row["step"] == i,
                f"missing, duplicated or reordered step {i}")
        require(row["ok"] is True, f"failed sample {i}")
        require(row["previous"] == previous, f"broken hash link at step {i}")
        elapsed, late = row["elapsed"], row["late"]
        require(finite_number(elapsed) and finite_number(late) and
                elapsed >= 0 and late >= 0 and late < LIMIT,
                f"invalid sample timing at step {i}")
        require(abs(elapsed - i * INTERVAL - late) <= 0.002,
                f"recorded elapsed time and scheduling delay disagree at step {i}")
        instant = parse_utc(row["utc"])
        if first is None:
            first = instant
            require(elapsed < LIMIT, "invalid first sample time")
        else:
            require(instant > last and elapsed > last_elapsed,
                    f"non-increasing sample time at step {i}")
        # Drift between the recorded first sample and each subsequent sample.
        # The unrecorded original clock reads cannot be recovered from this log.
        utc_elapsed = (instant - first).total_seconds()
        require(abs(utc_elapsed - (elapsed - rows[0]["elapsed"])) < LIMIT,
                f"recorded clock divergence at step {i}")
        last, last_elapsed = instant, elapsed
        max_lag = max(max_lag, late)
        previous = sha256(json.dumps(row, sort_keys=True).encode("utf-8"))

    terminal = rows[-1]
    require(isinstance(terminal, dict) and set(terminal) == COMPLETION_KEYS,
            "missing or malformed completion row")
    require(terminal["completed"] is True, "completion not recorded")
    require(terminal["hash"] == previous == EXPECTED_TERMINAL,
            "incorrect terminal chain digest")
    duration = terminal["elapsed"]
    require(finite_number(duration) and duration >= DURATION and
            duration >= last_elapsed, "insufficient monotonic completion time")
    for prefix in EXPECTED_PREFIXES:
        prefix_bytes = b"".join(lines[:prefix["samples"]])
        require(len(prefix_bytes) == prefix["bytes"] and
                sha256(prefix_bytes) == prefix["sha256"],
                f"earlier checkpoint mismatch ({prefix['samples']} samples)")
    require(len(raw) == EXPECTED_BYTES and sha256(raw) == EXPECTED_SHA,
            "record differs from the selected original bytes")

    result = parse_json(result_path.read_bytes())
    require(result["schema"] == "EHCO_ISOLATED_GOVERNANCE_CONTINUITY_V1",
            "unexpected results schema")
    study, m, d, record = (result[k] for k in
                            ("study", "measurements", "derived", "record"))
    require(study["scheduled_interval_seconds"] == INTERVAL and
            study["interruption_limit_seconds"] == LIMIT and
            study["required_duration_seconds"] == DURATION,
            "study bounds disagree")
    require(record["file"] == "elapsed.jsonl" and
            record["bytes"] == len(raw) and record["sha256"] == sha256(raw) and
            record["terminal_digest"] == previous and
            record["earlier_prefixes"] == EXPECTED_PREFIXES,
            "declared record identity or prefix claims disagree")
    require(m["scheduled_samples"] == m["successful_samples"] == SAMPLES and
            all(type(m[k]) is int and m[k] == 0 for k in
                ("failed_samples", "missed_samples", "duplicate_samples",
                 "interruption_records")) and m["completed"] is True,
            "declared sample counts disagree")
    utc_span = (last - first).total_seconds()
    require(close(m["monotonic_completion_seconds"], duration) and
            close(m["last_sample_monotonic_seconds"], last_elapsed) and
            close(m["logged_utc_span_seconds"], utc_span) and
            close(m["maximum_schedule_delay_ms"], max_lag * 1000) and
            m["first_sample_utc"] == rows[0]["utc"] and
            m["last_sample_utc"] == rows[-2]["utc"],
            "declared recorded timing disagrees")
    for label, instant in (("first", first), ("last", last)):
        atlantic = datetime.fromisoformat(m[f"{label}_sample_atlantic"])
        require(atlantic.utcoffset() == timedelta(hours=-4) and
                atlantic == instant, "declared Atlantic timestamp disagrees")
    require(study["date_start_atlantic"] ==
            m["first_sample_atlantic"][:10] and
            study["date_end_atlantic"] == m["last_sample_atlantic"][:10],
            "declared study dates disagree")

    # Recompute expected-condition totals from composite success rows only.
    mechanisms = [("participation_integrity", 3),
                  ("result_integrity", 2), ("evidence_integrity", 2)]
    require(len(d["mechanisms"]) == len(mechanisms), "wrong mechanism count")
    for item, (name, per_sample) in zip(d["mechanisms"], mechanisms):
        require(item["id"] == name and
                item["conditions_per_successful_sample"] == per_sample and
                item["expected_conditions"] ==
                item["satisfied_conditions"] == SAMPLES * per_sample,
                "declared mechanism count disagrees")
    require(d["scenarios_per_successful_sample"] == 3 and
            d["conditions_per_successful_sample"] == 7 and
            d["successful_component_scenarios"] == SAMPLES * 3 and
            d["satisfied_expected_conditions"] == SAMPLES * 7,
            "declared derived totals disagree")
    # The separate error log and original checker are not included.
    # Their source observations and prose claims are outside this checker.
    return {
        "record_verification": "PASS",
        "successful_samples": SAMPLES,
        "component_scenarios": SAMPLES * 3,
        "derived_satisfied_expected_conditions": SAMPLES * 7,
        "monotonic_completion_seconds": duration,
        "logged_utc_span_seconds": utc_span,
        "max_schedule_delay_ms": round(max_lag * 1000),
        "earlier_prefixes_verified": len(EXPECTED_PREFIXES),
        "file_sha256": sha256(raw),
        "terminal_digest": previous,
        "scope": "Retained record consistency only; underlying experiment not executed.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    folder = Path(__file__).resolve().parent
    parser.add_argument("--log", type=Path, default=folder / "elapsed.jsonl")
    parser.add_argument("--result", type=Path, default=folder / "PUBLIC_RESULT.json")
    args = parser.parse_args()
    try:
        print(json.dumps(validate(args.log, args.result), indent=2))
    except (OSError, ValueError, OverflowError, TypeError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
