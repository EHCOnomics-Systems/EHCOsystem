# Range Reactor: recompute published work reductions

This candidate uses only fields already present in the accepted historical public record for RR-EXPLORATION-AB-001. It does not reproduce the benchmark or publish its private measurements.

## Inputs and procedure

Obtain the exact public result at revision `150d7111b648f64993d88836b16f66f1b22f41a0`:

[Published result](https://github.com/EHCOnomics-Systems/EHCOsystem/blob/150d7111b648f64993d88836b16f66f1b22f41a0/range-reactor/evidence/operational-closure-v1/PUBLIC_RESULT.json)

Save its raw bytes as PUBLIC_RESULT.json. From this package directory, run with Python 3.10 or later:

```bash
python3 -B verify_recomputation.py --public-result PUBLIC_RESULT.json
```

The verifier requires exact SHA-256 and Git blob identity of the published source, then checks the input fields against that source and recomputes:

- State work: 100 × (1 − 64 / 1957) = 96.729688%.
- Transition work: 100 × (1 − 192 / 1956) = 90.184049%.

The record reports 720 histories in each mode and 82 selected semantic tests passed, zero failed. These are record-consistency checks, not a new proof of semantic equivalence or a replay of those tests.

The published 14.304307x wall-clock, 14.208722x CPU-time and 94.755854% Python tracemalloc peak-allocation reduction remain reported historical results, not recomputed from this public input. The original measured samples and allocation values are not disclosed here.

Scope: ten measured pairs, two warm-up pairs, selected historical matched workload; CPython 3.11.16 physical Docker Linux execution. No general performance, energy, total system memory, current R2 integration, certification or independent third-party reproduction claim.

This is a candidate supplemental record-arithmetic route. It does not replace the accepted public result or its existing verification instructions.
