# 48 hours of isolated governance checks

What happens when a participant disappears, a saved result changes, or a source of evidence is withdrawn?

From December 20 to 22, 2026 (Atlantic time), an isolated EHCO component study exercised those three conditions once per minute for 48 measured hours. It used actual component code, controlled test inputs and retained state, with no language model, external network service or live credentials.

## Results

| What was checked | Satisfied expected conditions |
| --- | ---: |
| Participant record present, removed and restored | 8,643/8,643 |
| Valid saved result accepted and altered result rejected | 5,762/5,762 |
| Withdrawn-source claim withheld and retained-source claim accepted | 5,762/5,762 |
| **Total** | **20,167/20,167** |

Every one of the 2,881 scheduled samples passed. Each sample exercised three component scenarios (8,643 in total) containing seven primary expected conditions (20,167 in total). These counts describe the same samples at different levels; they are not additional independent trials. The log records one success row after all seven conditions pass, not seven individual timestamps.

| Measurement | Result |
| --- | --- |
| Completed scheduled samples | 2,881/2,881 |
| Recorded failed, missed, duplicated or interrupted samples | 0 each |
| Elapsed time through completion (monotonic clock) | 172,800.083312200 seconds |
| Difference between first and last logged UTC timestamps | 172,797.153630 seconds |
| Largest sample scheduling delay | 163 milliseconds |
| Retained error log | 0 bytes |

The monotonic clock, which measures elapsed time, establishes duration. The first and last logged UTC timestamps span approximately 2.85 seconds less than 48 hours; both recorded clocks remain within the study's 60-second interruption limit. The 163 ms measures scheduling delay only.

## What the three checks mean

1. **Participation integrity.** A valid fixture registration is recognized. Removing the registration causes its next registry lookup to reject the missing roster. Restoring the registration makes it visible again. This tests recognition on lookup, not background failure notification or the time taken to detect a physical outage.
2. **Result integrity.** A valid bound response is accepted against retained state. After reopening the saved ledger, an altered result for the same request is rejected.
3. **Evidence integrity.** A claim tied to withdrawn fixture evidence is withheld. A claim tied to retained evidence is accepted.

The significance is repeated enforcement of these governing conditions over the measured study period without language-model participation. The study is scoped to isolated component mechanisms and controlled inputs. It does not establish continuous full-stack uptime, behavior between samples, live authority withdrawal, production security, end-to-end availability, immediate detection latency, downstream external effects, independently reproduced enforcement, or industry priority. It does not change accepted Runtime standing.

## Inspect the record

- [Machine-readable results](PUBLIC_RESULT.json): measurements, derived counts, file identity, earlier checkpoint prefixes and limitations.
- [Original retained sample record](elapsed.jsonl): 2,881 ordered sample rows and one terminal completion row, exact bytes.
- [Offline record checker](check.py): standard-library Python 3; no network or external packages.

Download all four files into one directory and run:

```sh
python -B check.py
```

The checker validates the selected log's byte identity, ordered samples, recorded flags, clock bounds, digest chain, completion and earlier checkpoint prefixes. It recomputes the reported condition counts from the composite successes and verifies the projected numeric results. The earlier prefixes are checked using their retained byte lengths and SHA-256 values; earlier duplicate logs are not included. The empty original error log is represented by its recorded size; the error log is not included.

This is an offline record consistency check. It cannot rerun the component experiment, independently witness the original execution, or establish authenticity of a substitute record and substitute verifier. The underlying implementation and custody records remain private.
