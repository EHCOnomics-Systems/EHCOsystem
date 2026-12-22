# Same final score. Same steps?

Two calculations finished at **2.175**. Could you tell from that number alone how each one got there?

| Stage | Record A | Record B |
| --- | ---: | ---: |
| Start | 1.760 | 1.757 |
| Step 1 | **1.935** | **1.932** |
| Step 2 | 2.059 | 2.059 |
| Step 3 | 2.145 | 2.145 |
| Final | **2.175** | **2.175** |

Each time the calculation went one step deeper, we saved a score. Both original records passed when the system repeated the calculations and checked the steps.

We made a copy of A. We took **1.932** from B and put it in place of **1.935**. Everything else stayed the same.

**The check stopped at step 1.** The calculation produced 1.935. The copy said 1.932. The final score on the copy still read 2.175.

We put 1.935 back. A passed again. We did the same thing in the other direction with B and saw the same pattern.

## Why this matters

If you only kept the last number, you would miss the change. With a record of each step, you can point to where the numbers first disagree.

## Try it offline

Open [index.html](index.html) in a browser from a local copy. Choose a record, copy the other score, then restore it. The page compares the numbers and shows the decisions recorded in the test. It works offline.

To check the numbers separately, run `python3 check.py` from the same folder. You can also compare your own five scores with one of the records.

```text
python3 check.py A 1.760 1.932 2.059 2.145 2.175
```

The example should report a difference at step 1 and a matching final score.

## What the offline example covers

On December 21, 2026, EHCOnomics checked these two records on Windows and Linux. Each system used its own local records. Both accepted the originals, rejected the changed copies and accepted the restored records. The score describes a step in a calculation. It says nothing about whether an answer is correct.

The page and command compare the displayed scores. The full test used private software to repeat each calculation from its input. These two examples do not establish that every change would be caught, that a full record can be moved between computers, or that an external action was prevented.

## What the Runtime did in a separate test

**The final score stayed at 2.175. Changing one earlier score stopped the call in all 16 paired trials.** In each trial the Runtime checked a changed copy first. It withheld the request before Range Reactor received a call. When the test supplied the intact record under the same conditions, the call went through.

The following results come from EHCOnomics tests on December 21, 2026. The first three rows describe calculations and replay checks. The last three describe decisions on an isolated Runtime path with one fixed Range Reactor program.

| Check | Observed result | What was counted |
| --- | ---: | --- |
| Return to the correct caller | 739/739 | Returns across 244 recursive calculations. Of 313 inputs, 68 finished at the first step and one was withheld. |
| Substituted histories rejected | 516/516 | 258 pairs tested in both directions. The pairs shared 67 original cases. All 67 originals passed replay. |
| Intermediate edits rejected | 1,485/1,485 | Three separate edits at each of 495 intermediate steps. All 244 original controls passed replay. |
| Changed records stopped before a call | 52/52 | Five prompts in two orders, including ten edits after an earlier success. Ten intact requests reached the program. |
| Single changed score stopped before a call | 16/16 | Repeated trials on two inputs. The final score stayed the same. |
| Corresponding intact request reached the program | 16/16 | The original record in each of those same 16 trials. |

These counts overlap. Each row answers a separate question. The tests show that the history could affect permission to proceed on this path. They do not establish answer accuracy, continuous authorization or whether a score selects an action.

The offline example above lets you compare the scores. It cannot reproduce the Runtime trials or verify a live decision. See the [public claim registry](../../../../assurance/PUBLIC-CLAIM-REGISTRY.json) for the identities of the three files and [verification instructions](../../../../VERIFY.md) for repository checks.
