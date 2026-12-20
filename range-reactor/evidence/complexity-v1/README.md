# Range Reactor: computational complexity and cross-environment results

The December 14, 2026 bounded computational-economics exercise retained 63 matched measurement pairs across four local and three Docker Cloud runs. The selected oracle projection and all histories were preserved in each matched independent-obligation workload class.

| Obligations | States: literal / reduced | Transitions: literal / reduced | Histories preserved | Peak Python allocation reduction |
|---:|---:|---:|---:|---:|
| 3 | 16 / 8 | 15 / 12 | 6 | 33.35% |
| 4 | 65 / 16 | 64 / 32 | 24 | 65.02% |
| 5 | 326 / 32 | 325 / 80 | 120 | 86.94% |

| Obligations | Local CPU reduction | Cloud CPU reduction | Local median run wall speedup | Cloud median run wall speedup |
|---:|---:|---:|---:|---:|
| 3 | 13.73% | 19.66% | 1.226x | 1.249x |
| 4 | 58.85% | 54.35% | 2.284x | 2.186x |
| 5 | 81.70% | 81.24% | 5.315x | 5.323x |

CPU reductions use pooled medians within each host class. Wall speedups use the median of run-level median ratios. The initial local three-obligation wall ratio was 0.933x. Hardware was not normalized. Allocation measures Python peak allocation rather than resident memory. The selected component fixture used one CPU, 512 MiB, read-only filesystem and no network or live volume mounts.

## Derived computational economics

At the December 14, 2026 tariff reference of USD 0.000463 per vCPU-minute, the five-obligation cloud CPU medians of 13.900663 ms and 2.607152 ms yield USD 0.107267 and USD 0.020119 per projected million executions. These figures are CPU-only arithmetic scenarios.

## Evidence

[Machine-readable result](PUBLIC_RESULT.json) preserves numerical precision, the adverse observation, original source hashes and the subsequent bounded owner acceptance dated December 14. Internal offline recomputation verified 26 receipts and 103 retained source records. See the separately accepted [six-obligation operational-closure evidence](../operational-closure-v1/README.md).
