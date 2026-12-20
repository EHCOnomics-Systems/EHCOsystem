# Canonical Public Publication Register

This register records public source visibility, public evidence identity, and publication scope for `EHCOsystem`.

## Publication vocabulary

- **PRESENT_IN_REVISION** — present in the identified public source revision.
- **REGISTERED_RELEASE_IDENTITY** — declared repository release identity tracked separately from provider materialization.
- **HASH_PRESERVED_EVIDENCE** — byte-preserved evidence with cryptographic identity.
- **CURRENT_PUBLIC_EVIDENCE_IDENTITY** — machine-readable status token for the selected accepted evidence identity represented in the public repository through its public-safe record, receipt, and integrity anchors.

## Accepted EHCO AI-OS Runtime evidence identity

The selected accepted Runtime evidence identity represented publicly is **EHCO Full Flex Public Packet v1**.

- Schema: `EHCO_FULL_FLEX_PUBLIC_PACKET_V1`
- Established: `2026-08-30`
- Packet SHA-256: `7F80C27D085AE871A00AED412C6F20EA9A76CB0677C93AEBA381CD1FD70EC8E5`
- Clean package ZIP SHA-256: `DBF984B55731B5EA53C4D7F2A24F8CF4C0C4207E355EB8E6B1170113509F6B94`
- Runtime maturity represented: `REALIZED / COMPLETE_IN_ACCEPTED_SCOPE`
- Accepted standing represented: `52/53`
- Docker portability represented: `PRIMARY_ACCESSIBLE_RUNTIME_PROJECTION`
- Public front door: `runtime/README.md`
- Evidence index: `evidence/runtime/full-flex/v1/README.md`
- Public-safe machine record: `evidence/runtime/full-flex/v1/PUBLIC_SAFE_RECORD.json`
- Receipt: `evidence/runtime/full-flex/v1/PACKET_RECEIPT.json`

The accepted packet identity remains established by its hash and receipt. The public repository intentionally omits the raw accepted packet because those bytes contain internal source-routing metadata. Public-safe custody preserves the accepted identity and result without publishing that internal topology.

Historical Public Evidence Companion Packets 00–08 remain immutable event-time evidence and lineage.

## Registered repository release identity

- Version: `1.0.0`
- Registered tag name: `v1.0.0-public`
- Release title: `EHCOsystem Public Architecture and Evidence Baseline v1.0.0`

This is a repository-registered release identity. It does not by itself establish that GitHub currently materializes a tag or GitHub Release object with those names. Provider-owned tag and release objects, when present, establish provider materialization separately.

## Accepted public estate

| Artifact | Status | Canonical path | Public role |
|---|---|---|---|
| Repository front door | PRESENT_IN_REVISION | `README.md` | System orientation and reader route |
| Instantiated AI | PRESENT_IN_REVISION | `architecture/INSTANTIATED-AI.md` | Architectural category definition |
| EHCOsystem Technology Estate | PRESENT_IN_REVISION | `architecture/EHCO-TECHNOLOGY-ESTATE.md` | Ecosystem architecture and component map |
| Components and Runtime Relationships | PRESENT_IN_REVISION | `architecture/ecosystem-components-and-participation.md` | Component roles and lifecycle relationship separation |
| EHCO AI-OS Runtime | PRESENT_IN_REVISION | `runtime/README.md` | Runtime and Full Flex public route |
| Full Flex identity / public-safe record | CURRENT_PUBLIC_EVIDENCE_IDENTITY | `evidence/runtime/full-flex/v1/` | Accepted packet hash/receipt and public-safe Runtime record |
| EHCO Language Model | PRESENT_IN_REVISION | `language-model/README.md` | Mature deterministic computational-language component record |
| Language Model capability demonstration | PRESENT_IN_REVISION | `language-model/DETERMINISTIC-CAPABILITY-DEMONSTRATION.md` | Reader-oriented deterministic capability demonstration |
| Language Model Public Test Snapshot v1 | PRESENT_IN_REVISION | `language-model/evidence/public-test-snapshot-v1/` | Seven exact fixtures / 62 cases and qualification index |
| EHCO Range Reactor | PRESENT_IN_REVISION | `range-reactor/README.md` | Mature deterministic range/reasoning component record |
| Range Reactor Operational Closure v1 | PRESENT_IN_REVISION | `range-reactor/evidence/operational-closure-v1/` | Selected matched A/B and semantic closure result |
| Range Reactor Public Capability Snapshot v1 | PRESENT_IN_REVISION | `range-reactor/evidence/public-capability-snapshot-v1/` | Public-safe deterministic capability vectors |
| Public Architecture Diagrams | PRESENT_IN_REVISION | `architecture/diagrams/README.md` | Visual architecture relationships |
| Public dossier PDF | HASH_PRESERVED_EVIDENCE | `dossiers/EHCO_AI_OS_Governed_Operational_Architecture_Public_Edition_v1_8_LOCK_FINAL.pdf` | Controlled public architecture |
| Public Evidence Companion v1 | HASH_PRESERVED_EVIDENCE | `evidence/public-evidence-companion/v1/` | Historical Packets 00–08 |
| Canonical Public Claim Registry | PRESENT_IN_REVISION | `assurance/PUBLIC-CLAIM-REGISTRY.json` | Machine-readable public claims |
| Public validation | PRESENT_IN_REVISION | `verification/` | Exact-revision public repository qualification |

## Dated evidence supplements

| Artifact | Canonical path | Evidence class |
|---|---|---|
| Range Reactor cross-environment results | `range-reactor/evidence/complexity-v1/` | Selected measured and derived component results, December 14, 2026 |
| Runtime operational performance | `evidence/runtime/operational-performance/v1/` | Selected operational observations and derived resource economics, December 14, 2026 |
| Language Model machine qualification | `language-model/evidence/machine-qualification-v1/` | Accepted dated source qualification, October 21, 2026 |
| Development-control research qualification | `evidence/research/development-control/v1/` | Bounded local reference and accepted source qualification, November 2026 |

These supplements retain their individual evidence identities; their public artifact SHA-256 bindings are in the canonical claim registry. They do not replace the registered baseline release identity.

## Historical evidence package identity

The canonical dossier retains SHA-256:

```text
F489BA01961A12CF101B1F1DF57E6958456A0840BEB798B862FA97ACB030892D
```

## Publication relationship

The public source tree, accepted evidence identities, registered repository release identity, and provider-owned release objects are distinct records. The repository presents the strongest established public-safe state without requiring routine evidence refresh or republishing private source topology.
