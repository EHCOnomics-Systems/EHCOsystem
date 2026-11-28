# EHCOsystem Public Evidence

This directory contains the public evidence routes that support the EHCOsystem architecture and component records.

The public repository is organized **technology first, evidence second**: understand the system and component first, then use the evidence route for the proposition you want to inspect.

## Accepted Runtime / Full Flex

**EHCO AI-OS** is the realized Tier One Runtime with accepted standing **52/53** and accepted maturity **`REALIZED / COMPLETE_IN_ACCEPTED_SCOPE`**. `INSTANTIATED_EHCO_RUNTIME` owns Tier One Runtime authority and Runtime state.

The accepted **EHCO Full Flex Public Packet v1** is the selected public Runtime evidence identity represented by this repository:

```text
7F80C27D085AE871A00AED412C6F20EA9A76CB0677C93AEBA381CD1FD70EC8E5
```

The public repository publishes the [Full Flex public-safe record and evidence index](runtime/full-flex/v1/README.md), together with the accepted receipt and detached packet hash. The raw accepted packet remains in owning evidence custody because it contains internal source-routing metadata that is outside the public disclosure surface.

**[Start with the Runtime evidence page →](../runtime/README.md)**

## Language Model

The Language Model public evidence route includes:

- [Deterministic Capability Demonstration](../language-model/DETERMINISTIC-CAPABILITY-DEMONSTRATION.md)
- [Public Test Snapshot v1](../language-model/evidence/public-test-snapshot-v1/README.md) — seven exact fixture artifacts covering 62 cases
- [Qualification Test Index](../language-model/evidence/public-test-snapshot-v1/QUALIFICATION_TEST_INDEX_2026-08-24.md)

## Range Reactor

The Range Reactor public evidence route includes:

- [Operational Closure Evidence v1](../range-reactor/evidence/operational-closure-v1/README.md) — selected matched A/B result and 82/0 semantic closure
- [Public Capability Snapshot v1](../range-reactor/evidence/public-capability-snapshot-v1/README.md) — public-safe deterministic capability vectors

## Historical Public Evidence Companion

[`public-evidence-companion/v1/`](public-evidence-companion/v1/) contains immutable Packets 00–08. They preserve historical/event-time architecture, identity, observations, proof custody, manifests, receipts, and package closure.

These packets remain valid for the propositions and time windows they recorded. They provide deeper lineage behind the accepted architecture and evidence routes; they do not need to be reread to understand the public system at first contact.

## Evidence classes

Public material may represent controlled architecture, accepted artifact identity, public-safe evidence records, exact hashes and manifests, bounded fixtures, selected benchmark results, historical observations, and repository validation. Each route states the proposition and scope it supports.

Runtime authority and Runtime state remain owned by `INSTANTIATED_EHCO_RUNTIME`. Repository validation establishes integrity of the public representation for an exact revision; it does not replace the technical evidence that established an underlying system effect.

## Verify

Run:

```bash
python3 verification/verify_all_public.py
```

See [Public Repository Validation](../verification/README.md) for the canonical validation route.


## Public Evidence Extension v1

This additive layer preserves the accepted public launch baseline and presents selected historical measurements, dated November observations, machine-test records and bounded reference research. The October 6, 2026 records describe inspected artifacts, audit events, session identifiers and a specific Runtime packet, not live Runtime status. Historical R028 archive identity is not later R039 source or running-image identity.

- [Public Metrics v1](metrics/v1/README.md): nine bounded historical observations, including 7/7 artifact bindings, 585/585 event hashes/links/seal-reference presence, matching chain head, 396/396 session identifiers, 5/5 declared Range thresholds, 6/6 recorded proof stages, and R028 archive digest agreement.
- [Technology Proof v1](technology-proof/v1/README.md): evidence cards for EHCO AI-OS, EHCO Language Model and EHCO Range Reactor.
- [Extension claims](extensions/v1/CLAIMS.json) supplement the [accepted baseline claim registry](../assurance/PUBLIC-CLAIM-REGISTRY.json); the baseline registry is not replaced.
- [Extension manifest](extensions/v1/EXTENSION_MANIFEST.json): exact staged file and public dependency identities.

### Supplemental evidence

- [EHCO AI-OS, November 27 observation](extensions/v1/supplemental/ai-os-runtime/README.md): 7/7 declared source agreements, 721 inspected events and 483 reconciled session identifiers, plus packet-specific Range and proof results. The latest retained audit event was November 17 UTC.
- [EHCO Language Model R039](extensions/v1/supplemental/language-model/README.md): bounded November 18 machine-test records, with overlapping selections, applicability skips and formal maturity limits.
- [EHCO Range Reactor](extensions/v1/supplemental/range-reactor/README.md): recomputable work-count arithmetic from the already published matched historical record; timing and allocation remain recorded results.
- [Conditional computational proof preservation](extensions/v1/supplemental/research/README.md): Section 43.28 bounded reference research, including adverse module-granularity cost results. This is a reference-research route, not a fourth realized product.

The supplemental records preserve the October observations and distinguish measurement arithmetic, recorded source tests, recorded local Runtime inspection and reference replay. The public verifier recalculates only disclosed operands and recorded counts. Controlled examination of withheld inputs requires separate authorization; no independent external reproduction is asserted.

### What verification establishes

1. **Public byte/record validation:** checks file identity, declared counts, references and consistency. It does not replay undisclosed Runtime events or original physical benchmarks.
2. **Executable public proof:** the [public proof kernel](../proof/public-kernel/v1/README.md) performs a bounded, synthetic, model-free computation.
3. **Measurement recomputation:** requires disclosed measurement inputs and a defined calculation procedure. The supplemental Range Reactor route recomputes two work-count reductions from already published inputs; timing and allocation results are reported, not publicly recomputed. The original private measured dataset is not distributed or rerun.
4. **Controlled witnessed technical execution:** a separate examination route for proprietary implementations where disclosure is limited.
5. **Independent external reproduction:** the [published reproduction instructions](../reproduction/INDEPENDENT-REPRODUCTION.md) define a separate route and receipt. No independent third-party reproduction or certification is claimed here.

From the repository root run:

```bash
python3 verification/verify_public_evidence_extension_v1.py
```

This command runs the unchanged accepted public baseline verifier first, then validates the extension manifest, claims, historical metrics, cards and supplemental records, runs the public Range Reactor arithmetic verifier, and recomputes the disclosed packet threshold comparisons. Record consistency is not independent validation of technical effect.
