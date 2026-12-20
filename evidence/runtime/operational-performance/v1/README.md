# Runtime: operational performance, governance and computational economics

The December 14, 2026 owner-accepted bounded exercise retained the following operational observations and dated resource-price scenarios.

## Matched read workloads

Two approximately 45-second control/active measurement pairs completed 360 of 360 verified reads at about four per second. Counters cover 12 of 13 selected service cgroups, with Dashboard excluded and background, maintenance and measurement overhead included.

| Condition | Mean CPU cores | Mean sampled memory (GB) | Verified reads |
|---|---:|---:|---:|
| Control 1 | 0.700 | 0.555 | 0 |
| Active 1 | 0.990 | 0.547 | 180 |
| Control 2 | 0.707 | 0.547 | 0 |
| Active 2 | 1.038 | 0.553 | 180 |

Separate fixed-rate diagnostics completed 192 of 192 reads in six eight-second windows at two and six requests per second using one authorized principal. A separate isolated permission fixture passed 17 of 17 checks, with 100 verified permission decisions across ten fixture principals, 20 grants, 20 revocations and 40 audit rows. Each denominator retains its own experiment scope.

## Resource economics

The retained Railway tariff reference dated December 14, 2026 is USD 0.000463 per vCPU-minute and USD 0.000231 per decimal GB-minute. The formula is (CPU core-seconds times 0.000463 + sampled decimal GB-seconds times 0.000231) / 60.

| Resource-accounting scope | Derived USD |
|---|---:|
| Pooled 12-cgroup price per 1,000 verified reads | 0.002616 |
| Projected million verified reads | 2.615798 |
| 730-hour control scenarios | 19.805689 / 19.880299 |
| 730-hour active scenarios | 25.613181 / 26.645990 |
| Earlier two-cgroup price per 1,000 reads | 0.000813 |

These arithmetic scenarios assume constant observed rates. The different resource-coverage groups are not additive. They represent selected CPU and sampled memory accounting, rather than actual invoices, energy or complete delivery costs.

## Governed execution and renewal

Two of three governed attempts completed with identical computational results and verification bundles, distinct receipts and correlated persistent returns. The third was withheld; its exact reason was not recorded. The three attempts consumed 106.415366 CPU core-seconds. Including withheld consumption, the nine-cgroup resource-price scenario is USD 0.000489357 per verified completion, excluding external model charges.

Across three renewal events, 112 of 121 preflights passed and nine withheld during assertion/readback mismatch. Matching evidence returned without intervention. The withholding behavior preserves the fail-closed boundary; uninterrupted authorization currentness was not established. The USD 7.377460 maintenance scenario for 730 hours overlaps the consolidated resource group.

## Evidence

[Machine-readable result](PUBLIC_RESULT.json) retains source identities, measured counters, derived resource scenarios and all applicable limitations. Internal offline recomputation covered 26 receipts and 103 source records. The subsequent December 14 owner decision accepted the bounded measured exercise and custody closeout. The [accepted Full Flex record](../../full-flex/v1/README.md) retains its separate Runtime evidence identity.
