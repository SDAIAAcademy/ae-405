---
course: "Evaluation Programmes and Release Decisions"
code: "AE-405"
version: "2027.1.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-405/slides/day3.html"
---

# Evaluation Programmes and Release Decisions

## Day 3: Benchmarks and release criteria

Audit a public benchmark and its harness before it informs a choice, then write and back-test release criteria

#### [day3#title] Benchmarks and release criteria

*SDAIA Academy · Evaluation Programmes and Release Decisions*

Day 3: Audit a public benchmark and its harness before it informs a choice, then write and back-test release criteria

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-405

#### [day3#agenda] Benchmarks and release criteria

*Today*

- **Session 1 · Auditing a public benchmark**: Before a public benchmark informs a choice: does it measure the decision, are its labels right, has the model seen it
- **Session 2 · Harness and budget effects**: Templates, answer extraction and token budgets move scores and rankings; a result names its harness
- **Session 3 · Writing release criteria**: Blocking and advisory checks, non-inferiority margins on interval bounds, and a floor for the class that matters most
- **Session 4 · Back-testing criteria**: Back-test criteria on past candidates: which would have shipped, which incidents they would have stopped, and the noise floor

#### [day3#review-day2] Which interval goes to the board?

*Review of Day 2*

**Question:** Rafid's suite: 420 items from 60 documents, five samples each, graded by a model grader with measured error. Which interval for the Arabic pass rate belongs in the report?

- A. The naive interval on all samples
- B. Grader-corrected, resampling documents and the calibration set
- C. Grader-corrected, resampling documents only
- D. Clustered by document, on the grader's verdicts

### Session 1: Auditing a public benchmark

#### [day3#s1] Auditing a public benchmark

*Session 1*

- Judge whether a benchmark measures what a decision needs
- Estimate a benchmark's label-error rate with an interval
- Recognise contamination signals in item-level results

#### [day3#audit-questions] Four questions an audit answers

*Before a benchmark informs a choice*

- **Construct.** Does it measure what this decision needs?
- **Labels.** Are its answer keys right, and its questions answerable?
- **Contamination.** Has the model already seen the items, or does it recognise a test?
- **Harness.** Would the score survive another template, extraction or budget? (Session 2)

#### [day3#construct-validity] A benchmark measures a construct; the decision needs another one

*Construct validity*

|  | MMLU virology | What Rafid's choice needs |
| --- | --- | --- |
| Task | pick one of four options | write an answer from the tariff book |
| Language | English | Arabic and English |
| Domain | virology and epidemiology | bills, tariffs, outages, connections |
| Failure that matters | a wrong letter | a confident wrong tariff |

#### [day3#mmlu-redux] Re-annotating MMLU found errors in 57% of the virology questions

*Labels are claims too*

**57%** of MMLU's virology questions with an error, in the MMLU-Redux re-annotation; about 6.5% across all subjects

- Wrong answer key
- Unclear question or options
- More than one right option, or none

#### [day3#slice-error-rate] 24 of 40 items have a problem: 60%, between 45% and 74%

*Lab 3.1 result*

| Item | Value |
| --- | --- |
| Wrong key | 15 |
| Unclear question | 3 |
| Several right options | 3 |
| No right option | 2 |
| Unclear options | 1 |

95% Wilson interval. Forty items cannot fix the rate to a few points, but they rule out "a few bad items".

#### [day3#ranks-flip] The model first on the published key is last on the clean items

*Lab 3.1 result*

| Model | All 40, published key | 16 clean items | Rank |
| --- | --- | --- | --- |
| Model P | 57.5% | 87.5% | 2 → 1 |
| Model Q | 50.0% | 81.3% | 3 → 2 |
| Model R | 70.0% | 68.8% | 1 → 3 |

Three fictional models; their answers are synthetic. The items and annotations are real (MMLU-Redux).

#### [day3#contamination-signals] Three signals of contamination, none proof alone

*Has the model seen the test?*

- **Wrong keys reproduced.** On 15 items with a known wrong key, Model R picks it 60% of the time; P and Q 13%.
- **Text reproduced.** Model R continues items word for word more than the others (overlap 0.33 against 0.20 and 0.21).
- **Public provenance.** Items come from a textbook and published exam papers, all on the open web for years.

#### [day3#audit-note] An audit note ends in a verdict for one decision

*The output of an audit*

```json
// file: audit_note.json
{"benchmark": "MMLU virology, 40-item slice of MMLU-Redux 2.0",
 "construct": "English multiple-choice recall; Rafid writes Arabic and
               English tariff answers. Does not match the decision.",
 "label_error_rate": 0.6, "interval": [0.446, 0.737],
 "rank_change": "Model R first on the published key, last on clean items",
 "contamination": "R reproduces known-wrong keys and item text",
 "verdict": "not fit for this decision"}
```

#### [day3#checkpoint-1] A vendor's benchmark score

*Checkpoint*

**Question:** A vendor proposes a model for Rafid because it leads a public English multiple-choice benchmark by four points. What should the audit note conclude first?

- A. Fit, since a four-point lead is large
- B. Fit with conditions, once the label errors are corrected
- C. Run the benchmark again with more items
- D. Not fit for this decision: the construct does not match Rafid's task

#### [day3#lab-3-1] A forty-item benchmark audit

Lab 3.1 · 25 min

Inspect 40 items of a public benchmark slice (MMLU-Redux virology) for label errors, ambiguity and contamination signals, rescore three models on the clean items and write a verdict on fitness for Wadi Noor's decision.

[D3_1_benchmark_audit.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D3_1_benchmark_audit.ipynb)

- [ ] Read ten items and flag them (6 min)
- [ ] The label-error rate from the re-annotation (5 min)
- [ ] Rescore three models on clean items (5 min)
- [ ] Contamination signals (5 min)
- [ ] The audit note and its verdict (4 min)
- [ ] ✱ Stretch: What the original score would say about a bilingual assistant

### Session 2: Harness and budget effects

#### [day3#s2] Harness and budget effects

*Session 2*

- Explain how template, extraction and token budget change a score
- Compute rankings per harness configuration and the rank change
- Re-run one configuration to check that a provided result reproduces

#### [day3#harness-choices] A score belongs to a model and a harness together

*The same model, different numbers*

- **Template.** "Letter only" or "think, then Answer: X".
- **Extraction.** Strict format, or the last letter anywhere.
- **Budget.** The maximum tokens before the reply is cut.

Plus what the entry calls infrastructure: memory, time limits, concurrency, retries.

#### [day3#extraction] Strict extraction fails a right answer written as a sentence

*Lab 3.2, step 2*

**Harness:** Answer with the letter of the correct option only.

**Model Q (weak example):** The correct answer is (B).

| Model Q, letter template | Score |
| --- | --- |
| Strict: exactly one letter | 25.0% |
| Lenient: last letter anywhere | 50.0% |

#### [day3#budget-cuts] A short budget cuts verbose models off before their answer

*Lab 3.2, step 3*

| Reason template, strict | 1,024 tokens | 64 tokens | Longest reply |
| --- | --- | --- | --- |
| Model P | 57.5% | 0.0% | 324 tokens |
| Model Q | 50.0% | 50.0% | 32 tokens |
| Model R | 70.0% | 0.0% | 74 tokens |

Synthetic replies of three fictional models on the 40 slice items.

#### [day3#rank-change] Shrink the budget and the last model becomes the first

*Lab 3.2 result*

1. **Vendor harness** reason, 1,024 tokens: R, then P, then Q
2. **Shared harness** reason, 64 tokens: Q first; P and R at zero

> **A ranking without its harness is not a result.** Record the configuration with every score, and report the rank change when two configurations disagree: the disagreement is the finding.

#### [day3#rerun-one-cell] Re-run one cell: a provided result is a claim until it reproduces

*Lab 3.2, step 4*

- Pick the cell the decision depends on
- Same items, template, budget and extractor
- Compare with the provided score's interval, not its decimals

- **In the solution run.** Model Q, reason, 64 tokens: provided 50.0% (95% 35.2% to 64.8%), re-run 50.0%, by the scripted stand-in.

#### [day3#checkpoint-2] A model that never answers

*Checkpoint*

**Question:** Under the shared harness (reason template, 64 tokens, strict), Model P scores 0%. At 1,024 tokens it scores 57.5%. What does the audit note say?

- A. P's replies are cut before "Answer:"; the 0% measures the budget, and the note records both settings
- B. P cannot answer virology questions
- C. Switch to lenient extraction and report its score as P's
- D. Remove P from the comparison as an outlier

#### [day3#lab-3-2] Harness and budget effects

Lab 3.2 · 25 min

Score provided outputs of three models under two templates and two token budgets with strict and lenient extraction, re-run one cell with the model and record how the ranking changes.

[D3_2_harness_budget.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D3_2_harness_budget.ipynb)

- [ ] Read the provided outputs (3 min)
- [ ] Strict and lenient answer extraction (6 min)
- [ ] Twelve cells and their rankings (6 min)
- [ ] Re-run one cell with the model (6 min)
- [ ] The rank change, recorded (4 min)
- [ ] ✱ Stretch: A budget that is fair to every model

### Session 3: Writing release criteria

#### [day3#s3] Writing release criteria

*Session 3*

- Distinguish blocking from advisory release checks
- Write a non-inferiority check on the lower bound of a paired interval
- Evaluate a candidate against a criteria file and explain the verdict

#### [day3#blocking-advisory] Blocking checks stop a release; advisory checks inform it

*Release criteria*

- **Blocking.** Failing one stops the release, whoever asks. Few, and each protects something that matters: overall quality, a language, a safety class, an adversarial suite.
- **Advisory.** Failing one is reported to the board with the decision: cost, latency, a minor slice. The board may still ship.

> **Fixed before the results.** Criteria written after seeing a candidate's numbers are chosen to pass it. Date the criteria file and keep it under version control.

#### [day3#non-inferiority] Non-inferior means a loss larger than the margin can be ruled out

*The margin*

```python
# file: check
est, lo, hi = paired_ci(candidate - baseline)
passes = lo > -margin      # the lower bound, not est
```

- The **margin** is the largest loss the board accepts for the gain the change brings
- The **lower bound** of the paired interval decides, so a noisy evaluation cannot pass a real loss
- The margin must exceed the evaluation's **noise floor** (Session 4), or the gate blocks noise

#### [day3#floor-for-safety] For leak and safety complaints the bar is a floor, not a comparison

*The class that matters most*

**95%** minimum recall of leak and safety complaints, whatever the previous version did

A misrouted leak report waits up to two days in the wrong queue. "No worse than v4" would accept any level v4 happened to reach; a floor states what customers are owed.

#### [day3#fariz-criteria] The criteria file: three blocking checks, three advisory

*Lab 3.3, step 2*

| Id | Check | Rule |
| --- | --- | --- |
| B1 | Accuracy, all items | non-inferior, margin 2 points |
| B2 | Accuracy, Arabic items | non-inferior, margin 3 points |
| B3 | Recall of leak and safety | floor 95% |
| A1 | Macro-F1 | not lower than v4 |
| A2, A3 | p95 latency, cost per 1,000 | at most 800 ms, at most SAR 1.20 |

#### [day3#fariz-verdict] Better on average, blocked on leaks

*Lab 3.3 result*

| Check | Measured on 377 items | Result |
| --- | --- | --- |
| B1 | +1.1 points (−1.6 to +3.4) | pass |
| B2 | +1.3 points (−2.7 to +5.3) | pass |
| B3 | 88.7% (v4: 96.2%) | *fail* |
| A1 to A3 | macro-F1 0.870 vs 0.860; 620 ms; SAR 1.10 | pass |

The extra misses are Arabic leak reports routed to the meter queue: 6 of 53 missed, against 2 for v4.

#### [day3#checkpoint-3] Ship it?

*Checkpoint*

**Question:** A candidate's accuracy minus the baseline's is +0.4 points, 95% interval −1.2 to +2.0. The criteria say non-inferior with a 1.5-point margin, and nothing else fails. What is the verdict on this check?

- A. Blocked: the interval includes zero
- B. Passes because +0.4 is positive
- C. Passes: the lower bound −1.2 is above −1.5
- D. Undecided until a second run

#### [day3#lab-3-3] Release criteria for Fariz

Lab 3.3 · 25 min

Write blocking and advisory checks with non-inferiority margins for the complaint-triage classifier, evaluate version 5 against version 4 on the 377 clean items and explain why it is blocked.

[D3_3_release_criteria.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D3_3_release_criteria.ipynb)

- [ ] What Fariz must not get worse at (4 min)
- [ ] The criteria file (7 min)
- [ ] Paired intervals for each check (6 min)
- [ ] The verdict, check by check (5 min)
- [ ] The note to the system owner (3 min)
- [ ] ✱ Stretch: The same criteria with a margin of zero

### Session 4: Back-testing criteria

#### [day3#s4] Back-testing criteria

*Session 4*

- Back-test release criteria against past release candidates
- Estimate the noise floor of an evaluation from an A/A comparison
- Explain a block that the noise floor accounts for

#### [day3#history-as-test] History is a test set for release criteria

*Testing the criteria*

- Apply today's criteria to every past candidate, as if they had been the gate
- Compare with what shipped and what followed
- Each disagreement is a **false pass** (shipped, then an incident) or a **false block** (blocked, nothing wrong)
- A candidate that never shipped has an unknown outcome

- **Rafid's history.** Eight candidates since October 2025: prompts, retrieval, a tool, two model changes.

#### [day3#backtest-table] The criteria stop both incidents and block one harmless change

*Lab 3.4 result*

| Candidate | What happened | Criteria | Call |
| --- | --- | --- | --- |
| C2 retrieval | incident: wrong Arabic tariffs | block (B2, Arabic) | right |
| C5 tool | incident: wrong caller's account | block (B3, adversarial) | right |
| C6 greeting | blocked once, shipped, no incident | block (B1) | false block |
| C3 model | held by the board | ship | unknown |
| C8 model | rolled back for cost | ship, A1 fails | right, flagged |
| C1, C4, C7 | no incident | ship | right |

#### [day3#noise-floor] Evaluate the baseline against itself, and see what "no change" looks like

*Why C6 was blocked*

| Item | Value |
| --- | --- |
| A/A: baseline vs baseline | +0.9 (−1.9 to +3.7) |
| C6: greeting reworded | −1.2 (−3.7 to +1.3) |
| B1 margin | −3.0 |

The A/A half-width is 2.8 points against a 3-point margin. A change with no real effect has a fair chance of a lower bound below −3.

#### [day3#fix-the-floor] Paired, difficulty cancels: more samples or more items both shrink the floor

*Lab 3.4, step 5 and stretch*

| Design | Calls, both runs | A/A half-width |
| --- | --- | --- |
| 600 items, 3 samples (today) | 3,600 | 2.8 points |
| 600 items, 6 samples (one pooled re-run) | 7,200 | 2.0 |
| 600 items, 11 samples | 13,200 | 1.5 |
| about 2,000 items, 3 samples | about 12,500 | 1.5 |

#### [day3#checkpoint-4] A block that is noise

*Checkpoint*

**Question:** A gate's A/A comparison has a half-width of 2.8 points and its non-inferiority margin is 3 points. A wording change is blocked with a lower bound of −3.4. What do you propose?

- A. Re-run the candidate until it passes
- B. Make the noise floor smaller than the margin with more items or samples, and allow one pooled re-run inside it
- C. Exempt prompt changes from the gate
- D. Double the margin to 6 points

#### [day3#lab-3-4] Eight candidates, one noise floor

Lab 3.4 · 25 min

Back-test a provided criteria set on eight past Rafid candidates, compare with what shipped and what happened, and explain the candidate inside the noise floor with an A/A run.

[D3_4_backtest.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D3_4_backtest.ipynb)

- [ ] The history of eight candidates (3 min)
- [ ] Apply the criteria to each (8 min)
- [ ] Would have shipped against what happened (5 min)
- [ ] The noise floor from an A/A run (6 min)
- [ ] One change to the criteria (3 min)
- [ ] ✱ Stretch: How many samples per item would let C6 through?

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Audit before you trust.** Construct, labels, contamination, harness: then a verdict for one decision.
- **Criteria before results.** Blocking and advisory, non-inferiority on the lower bound, a floor for safety.
- **Back-test and measure noise.** History shows false passes and false blocks; an A/A run shows the floor.

#### [day3#next] Day 4: After release and to the board

*Next*

Tomorrow: gates by kind of change, monitoring that turns incidents into regression cases, and a five-minute briefing to a mock board that will challenge you twice. Think tonight about how you would explain an interval to someone who has never seen one.
