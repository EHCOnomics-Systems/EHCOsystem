# EHCOsystem Public Evidence

**What did we test, what did we find, and how can you check it?**

This is where you can examine the results behind the EHCOsystem architecture. Start with the [architecture](../architecture/INSTANTIATED-AI.md) to understand how it works, or go straight to [Testing and Results](#testing-and-results) to see the measurements.

Each study explains what was tested, what the results establish and what they do not establish. Some public examples run fresh computations; other checkers verify the original retained records. These are different kinds of evidence.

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

## Testing and Results

- [48 hours of isolated governance checks](runtime/governance-continuity/v1/README.md): 2,881 of 2,881 scheduled samples passed in a controlled study of three isolated governance mechanisms without a language model. The study checked what happens when a participant record is removed and restored, a saved result is altered or a source of evidence is withdrawn. This was not a full-system uptime test. Examine the original record and run the offline checker to verify record consistency.
- [Recursive computational integrity](research/recursion-history/v1/README.md). Two calculations ended at 2.175. Try changing an earlier score offline, then see how the Runtime handled changed records in separate trials.
- [Range Reactor cross-environment results](../range-reactor/evidence/complexity-v1/README.md): 63 matched measurements, three workload sizes and derived CPU-only economics.
- [Runtime operational performance and economics](runtime/operational-performance/v1/README.md): matched read/resource observations, governed execution, authorization renewal and dated resource-price scenarios.
- [Language Model accepted machine qualification](../language-model/evidence/machine-qualification-v1/README.md): 93/93 sustained machine qualification and separate selected suites.
- [Bounded development-control research](research/development-control/v1/README.md): 1,029 matched evidence-independence fixtures, with original and corrected dispositions.

- [Selected technology-estate qualifications and results](estate/qualification-v1/README.md): bounded retained evidence across Runtime and portability, native computational language and reasoning, Anchor/RAG, Prime/Agent Connect, Nexus/Dashboard, research/custody and applications; with distinct evidence dates, classes and limits.

Each dated supplement identifies its measurement scope, acceptance and provenance. Existing accepted evidence remains separately identified.

## Research and technical partnership

EHCOnomics maintains computational evidence supporting the architecture, operation, governance, performance and economics of Instantiated AI. Third parties are currently examining this evidence. EHCOnomics welcomes partnerships with research institutions, computational scientists, technology organizations and industry participants interested in examining the evidence, advancing computational research and exploring applications of Instantiated AI. The [technical diligence route](../ECOSYSTEM-DILIGENCE.md) and [verification materials](../VERIFY.md) support examination and collaborative development.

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
