# EHCOsystem Technology Proof v1

This directory provides proof-led public cards for selected EHCO technologies.

The cards are intentionally concise. They answer:

1. What is the technology?
2. What has been built?
3. What has it demonstrated?
4. What measurable proof supports it?
5. How is it designed to be deployed or applied?
6. Where is the public verification route?

## First-wave cards

- [EHCO AI-OS](EHCO_AI_OS.json)
- [EHCO Language Model](EHCO_LANGUAGE_MODEL.json)
- [EHCO Range Reactor](EHCO_RANGE_REACTOR.json)

These cards do not publish the private readiness matrix or internal engineering backlog.

They are dated, bounded summaries of selected historical capability, fixture identity and measured evidence. The Language Model fixture snapshot is expected-case evidence, not an executed public pass count. Range Reactor performance applies to the historical matched workload, not current R2 integration. The AI-OS October observations do not establish current Runtime status. Public verification checks the disclosed record and does not rerun the underlying private measurements.

## Supplemental evidence for examination

- [EHCO AI-OS, November 27 observation](../../extensions/v1/supplemental/ai-os-runtime/README.md)
- [EHCO Language Model R039 machine-test record](../../extensions/v1/supplemental/language-model/README.md)
- [EHCO Range Reactor work-count recomputation](../../extensions/v1/supplemental/range-reactor/README.md)
- [Bounded reference research](../../extensions/v1/supplemental/research/README.md) (separate from the three technology cards)

The historical card records are retained. The supplemental records have their own date, scope and verification class.

## Verify

Run from the repository root:

```bash
python3 verification/verify_public_evidence_extension_v1.py
```
