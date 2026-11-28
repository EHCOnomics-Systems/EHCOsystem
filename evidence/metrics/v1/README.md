# EHCOsystem Public Metrics v1

This directory records nine selected bounded historical observations from the October 6, 2026 EHCO technical evidence record. They are not current Runtime measurements.

The purpose is straightforward:

> **Show what was built, show what was measured, and state exactly what each measurement proves.**

## EHCO AI-OS

The selected Runtime evidence records:

- **7/7** declared Runtime-bound implementation artifacts matched exact source bytes;
- **585/585** inspected audit-event hashes validated;
- **585/585** expected previous-event links validated;
- **585/585** inspected audit events carried Runtime-seal references;
- audit-chain head reconciliation: **MATCH**;
- **396/396** unique audited session identifiers reconciled to the continuity store;
- **5/5** declared Range dimensions cleared their declared thresholds in the inspected Runtime packet; and
- **6/6** declared proof stages were recorded valid.

These metrics add measurement depth to the existing accepted Runtime / Full Flex public evidence.

## EHCO Language Model

The selected release evidence records:

- LM R028 image archive identity: **MATCH** by SHA-256 between the observed archive and the declared release/control identity.

The separately recorded declared and observed R028 archive SHA-256 values are compared for equality. R028 is historical, not the later R039 product source or a running image.

## Later bounded observation

The [November 27 AI-OS operational observation](../../extensions/v1/supplemental/ai-os-runtime/README.md) is a separate eight-metric record. The latest retained audit event was November 17 UTC. The October values and metric identities in this directory remain unchanged.

## Verification boundary

`METRICS.json` publishes the governed object, numerator, denominator, result, public-safe evidence identities, and proof ceiling for each selected metric.

The extension verifier checks the manifest-bound record, distinct declared/observed archive digest, metric values and evidence references. It does not rehash undisclosed event payloads or regenerate measurements. Session reconciliation refers to identifiers only, seal-reference coverage refers to presence only, and Range/proof observations refer to the inspected packet.

The underlying technical measurements were established from owning source/Runtime evidence. Private Runtime data and proprietary source are not distributed by this public projection.

This separation is intentional:

```text
PUBLIC METRIC VERIFICATION
!=
PUBLICATION OF PRIVATE RUNTIME DATA
```

## Related evidence

- [EHCO AI-OS Runtime evidence](../../../runtime/README.md)
- [Full Flex public-safe Runtime evidence](../../runtime/full-flex/v1/README.md)
- [Language Model public evidence](../../../language-model/README.md)
- [Range Reactor public evidence](../../../range-reactor/README.md)

Run the extension verifier from the repository root:

```bash
python3 verification/verify_public_evidence_extension_v1.py
```
