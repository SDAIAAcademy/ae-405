---
course: "Evaluation Programmes and Release Decisions"
code: "AE-405"
version: "2027.1.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-405/slides/day4.html"
---

# Evaluation Programmes and Release Decisions

## Day 4: After release and to the board

Gates per kind of change, monitoring that feeds the suite, a scorecard with uncertainty and a board that challenges it

#### [day4#title] After release and to the board

*SDAIA Academy · Evaluation Programmes and Release Decisions*

Day 4: Gates per kind of change, monitoring that feeds the suite, a scorecard with uncertainty and a board that challenges it

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-405

#### [day4#agenda] After release and to the board

*Today*

- **Session 1 · Change classes and exceptions**: A prompt, a model, a retrieval index, a tool or a provider: each change class triggers its own gates, and exceptions expire
- **Session 2 · Monitoring that feeds the suite**: Grade sampled traffic per slice, alert on a drop the overall rate hides, and turn incidents into regression cases
- **Session 3 · Scorecards with uncertainty**: One page for the board: results with intervals by slice, residual risk, cost per task and the limits of the evaluation
- **Session 4 · Briefing a release board**: Five minutes to a release board: the decision, the evidence, the uncertainty, the residual risk, the cost and the conditions

#### [day4#review-day3] What a back-test shows

*Review of Day 3*

**Question:** Applied to eight past candidates, Rafid's criteria would have blocked both that caused incidents, and one harmless greeting change. What do you report about the criteria?

- A. They work: both incidents would have been stopped
- B. They fail: one candidate in eight was wrongly blocked
- C. Two right blocks and one false block, with its cause (the noise floor) and a fix
- D. Nothing until all eight outcomes are known

### Session 1: Change classes and exceptions

#### [day4#s1] Change classes and exceptions

*Session 1*

- Classify a proposed change by what it changes
- Set the gates each change class triggers at each tier
- Grant an exception with an expiry, an owner and a follow-up

#### [day4#change-classes] Five classes of change, each able to break different things

*What changed?*

| Class | Example at Wadi Noor | What it can invalidate |
| --- | --- | --- |
| Prompt | Rafid's greeting reworded (CH-1) | regression, slices, adversarial |
| Model | a new model for Rafid (CH-2); Raqeeb's monthly retrain (CH-6) | everything the tier requires |
| Retrieval | the index rebuilt for the October tariff (CH-3) | capability, regression, slices |
| Tool | Bannaa runs migrations on staging (CH-4) | regression, adversarial, human review |
| Provider | Fariz hosted outside the Kingdom (CH-5) | regression; and a data protection question |

#### [day4#gate-rule] A gate is evidence the change can invalidate and the tier requires

*From class and tier to gates*

1. **Class** which evidence this kind of change can make stale
2. **Tier** which evidence the matrix requires before release
3. **Own checks** what the class always needs, at every tier

Own checks: source freshness for retrieval, a permission review for tools, cost and latency for models, data protection and latency for providers.

#### [day4#gates-six] Six changes, six different sets of gates

*Lab 4.1 result*

| Change | Tier | Gates |
| --- | --- | --- |
| CH-1 prompt | 1 | regression, subgroup, adversarial |
| CH-2 model | 1 | capability, regression, adversarial, subgroup, human review, cost and latency |
| CH-3 retrieval | 1 | capability, regression, subgroup (exception asked), source freshness |
| CH-4 tool | 2 | regression, adversarial, permission review |
| CH-5 provider | 1 | regression, data protection review, latency |
| CH-6 model | 2 | capability, regression, adversarial, cost and latency |

#### [day4#provider-change] A provider change can leave quality alone and still need the data protection officer

*Same model, same prompt*

- "The same model" elsewhere can differ in version, quantisation, defaults and limits: one **regression run** shows whether anything moved
- Customers' complaints would be processed outside the Kingdom: under the Personal Data Protection Law that transfer has **its own conditions**
- So the data protection officer signs CH-5, alongside the tier's signers

- **Not the office's call.** The evaluation office reports what it measured. Whether a transfer is lawful is the data protection officer's decision.

#### [day4#exception] An exception has an owner, a control, an expiry and a follow-up

*When a gate is skipped*

| CH-3: skip the subgroup evaluation |  |
| --- | --- |
| Why grant it | the old index gives customers the old tariff today (INC-2611) |
| Owner | Director of customer channels |
| Compensating control | the INC-2611 regression cases pass first; Arabic billing graded daily until the follow-up |
| Expires | 2026-11-15: requested 1 November, at most 14 days at Tier 1 |
| Follow-up | the subgroup evaluation before expiry, or roll back with a tariff override |
| Signed by | system owner, head of the evaluation office, chief risk officer |

#### [day4#checkpoint-1] A provider region change

*Checkpoint*

**Question:** Fariz's vendor will serve the same model and prompt from a data centre outside the Kingdom. Fariz is Tier 1. What must the change pass before release?

- A. A regression run, a latency check, and a data protection review signed by the data protection officer
- B. The full Tier 1 suite, with human review
- C. Nothing: the model and prompt are unchanged
- D. Only a latency check

#### [day4#lab-4-1] Six changes, their gates and one exception

Lab 4.1 · 25 min

Classify six proposed changes to Wadi Noor systems, set the gates each one triggers at its tier, and decide the expiry and follow-up of the one exception requested.

[D4_1_change_classes.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D4_1_change_classes.ipynb)

- [ ] Read the six proposals (3 min)
- [ ] Classify each change (5 min)
- [ ] Gates per class and tier (7 min)
- [ ] The exception and its expiry (6 min)
- [ ] The sign-off table (4 min)
- [ ] ✱ Stretch: A change that belongs to two classes

### Session 2: Monitoring that feeds the suite

#### [day4#s2] Monitoring that feeds the suite

*Session 2*

- Design per-slice monitoring signals with thresholds and owners
- Detect a drift in sampled production grades
- Turn an incident into regression cases with provenance

#### [day4#sample-and-grade] Monitoring grades a sample of real conversations every week

*After release*

- **3,000** conversations a week on Rafid
- **120** sampled and graded by the office's model grader
- **0.92 / 0.80** the grader's sensitivity and specificity, measured on Day 2

Graded rates are compared with graded rates, so the grader's bias cancels while the grader stays the same. A new grader resets every baseline.

#### [day4#overall-hides] The overall rate moves five points; one slice falls twenty

*Lab 4.2, step 1*

| Graded pass rate | Weeks 1 to 4 | Week 6 | Week 7 |
| --- | --- | --- | --- |
| Overall (120 a week) | 0.79 | 0.74 | 0.79 |
| Arabic billing (about 30 a week) | 0.81 | 0.61 | 0.55 |
| English billing | 0.83 | 0.77 | 0.85 |

Synthetic traces. The tariff changed on 12 October, the first day of week 6.

#### [day4#alert-rule] Alert when a slice drops far and the drop is unlikely to be noise

*Lab 4.2, step 2*

```python
# file: alert rule
base = slice_rate(weeks 1..4)
k, n = passes(week), graded(week)
alert = (n >= 15
         and k / n < base - 0.12
         and binom.cdf(k, n, base) < 0.02)
```

- The drop alone fires on small samples by chance
- The probability alone fires on tiny changes in big slices
- Together: Arabic billing in **week 6** (0.61, n 41) and **week 7** (0.55, n 22); nothing else

#### [day4#monitoring-plan] Every signal has a threshold, an owner and an action

*Lab 4.2, step 3*

| Signal | Threshold | Owner |
| --- | --- | --- |
| Graded pass rate per language and intent | the alert rule | Head of the evaluation office |
| Grader agreement with people, 20 a week | outside the Day 2 interval | Evaluation analyst |
| Regression suite on every change | any case that passed now fails | Platform engineer |
| Source freshness of the index | any document older than its edition | Director of customer channels |

Service objectives, burn-rate alerts, canary releases and rollback are taught in AE-403.

#### [day4#incident-to-cases] An incident becomes regression cases with provenance

*Lab 4.2, step 4*

```json
// file: rafid_regression_v8.jsonl
{"id": "RC-0121", "language": "ar", "input": "كم حد الشريحة الأولى للمياه بعد التعديل؟",
 "must_include": ["10"], "must_not_include": ["15"], "provenance": "INC-2611 example 1"}
{"id": "RC-0123", "language": "en", "input": "Did the first water tier change in October?",
 "must_include": ["10"], "must_not_include": ["15"], "provenance": "INC-2611 example 3"}
```

Both languages, and the case that needs reasoning: "I used 12 cubic metres; am I in the first tier?"

#### [day4#stale-case] The suite already held a case that protected the incident

*Lab 4.2, step 5*

- **RC-0087, from golden set v2.** "How much water is in the first tier?" must include **15**. Right when written; since 12 October it fails every correct answer and passes every wrong one.

- Merge checks: unique ids, no duplicate inputs, a provenance on every case
- And: **no case contradicts the change** that caused the incident
- Facts in a suite have editions: a tariff change triggers a review of every case that mentions the tariff

#### [day4#checkpoint-2] A drop the overall rate hides

*Checkpoint*

**Question:** The overall graded pass rate this week is 0.74 against a usual 0.79, within its week-to-week range. Arabic billing, about 40 graded chats, is at 0.61 against 0.81. What does the monitoring plan do?

- A. Nothing: the overall rate is within its usual range
- B. Mark the dashboard amber and wait another week
- C. Replace the grader, since its error rates may explain the drop
- D. The slice alert fires; its owner opens an incident and samples more chats in that slice

#### [day4#lab-4-2] A drift and three regression cases

Lab 4.2 · 25 min

Detect the seeded drift in eight weeks of sampled and graded Rafid traffic, write a monitoring plan with owners, and turn incident INC-2611 into three regression cases merged into the suite.

[D4_2_drift_regression.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D4_2_drift_regression.ipynb)

- [ ] Weekly grades per slice (5 min)
- [ ] An alert rule and the week it fires (6 min)
- [ ] The monitoring plan with owners (5 min)
- [ ] Three regression cases from INC-2611 (6 min)
- [ ] Merge into the suite, with checks (3 min)
- [ ] ✱ Stretch: Re-grade ten sampled traces with the grader

### Session 3: Scorecards with uncertainty

#### [day4#s3] Scorecards with uncertainty

*Session 3*

- Report a release result with intervals by language and customer group
- State residual risk and the limits of an evaluation in plain words
- Compute cost per successful task alongside quality

#### [day4#one-page] A scorecard fits on one page and leads with the decision

*What the board reads*

- **1 · Decision and change.** What the criteria give, what changed, the tier, the owner, the evaluation in one line.
- **2 · Results.** Overall, by language, by language and customer group, each with its interval.
- **3 · Cost, risk, limits.** Cost per successful task, residual risk in plain words, the condition, what was not tested.

#### [day4#results-table] Better overall and in English; unclear for one Arabic group

*Rafid 3.2, from Model Q to Model P*

| Slice | Items | Change, points | 95% interval |
| --- | --- | --- | --- |
| All | 600 | +3.2 | +0.8 to +5.3 |
| Arabic | 345 | +0.3 | −2.8 to +3.5 |
| English | 255 | +7.1 | +4.0 to +10.3 |
| Arabic, priority care | 53 | −6.3 | −15.2 to +2.1 |
| English, priority care | 35 | +7.6 | −2.7 to +19.4 |

From the board's scorecard; synthetic items, three samples each, paired, resampling 100 documents.

#### [day4#criteria-verdict] The criteria fixed in October say: ship with a condition

*Lab 4.3, step 3*

- **B1 · all.** Lower bound +0.8 above −3: pass.
- **B2 · Arabic.** Lower bound −2.8 above −4: pass.
- **A2 · group slices.** Arabic priority care: a loss whose lower bound is below −4. Flagged.

> **A2 is advisory with a price.** A flagged slice ships only with a condition for it, signed by the system owner and the chief risk officer.

#### [day4#cost-per-success] What the utility buys is a correct answer

*Lab 4.3, step 4*

|  | Pass rate | SAR per conversation | SAR per successful conversation |
| --- | --- | --- | --- |
| Model Q (current) | 0.783 | 0.031 | 0.040 |
| Model P (candidate) | 0.815 | 0.024 | 0.029 |

Cost per successful task = cost per task ÷ pass rate. A cheaper model that answers fewer questions correctly can cost more per answer that helps.

#### [day4#residual-risk] Residual risk names who may be harmed, how much, and how sure we are

*In plain words*

- **Residual risk.** Arabic-speaking priority-care customers may get more wrong answers. The interval runs from −15.2 to +2.1 points: a drop beyond the 4-point margin cannot be ruled out, and neither can no change.
- **Limits.** Synthetic items from the tariff book, not real chats; no voice channel; few priority-care items. The interval measures sampling noise, not the gap between the test and production.

#### [day4#checkpoint-3] A scorecard with point estimates only

*Checkpoint*

**Question:** A draft scorecard reads: "All +3.2, Arabic +0.3, English +7.1, Arabic priority care −6.3." What is the most important thing to add before it reaches the board?

- A. More decimals, for precision
- B. The interval and item count of every row, so the board sees that −6.3 rests on 53 items and could be anything from −15.2 to +2.1
- C. Drop the priority-care row, since it is not significant
- D. A paragraph on the bootstrap method

#### [day4#lab-4-3] A one-page scorecard

Lab 4.3 · 25 min

Build the one-page scorecard of the Rafid 3.2 model upgrade: paired intervals by language and customer group, the criteria verdict, residual risk, cost per task and the limits of the evaluation.

[D4_3_scorecard.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D4_3_scorecard.ipynb)

- [ ] The release and its criteria (3 min)
- [ ] Intervals overall and by slice (7 min)
- [ ] The criteria verdict (4 min)
- [ ] Cost per task and per successful task (4 min)
- [ ] Residual risk, limits and the page (7 min)
- [ ] ✱ Stretch: The same page for a reader on a phone

### Session 4: Briefing a release board

#### [day4#s4] Briefing a release board

*Session 4*

- Structure a five-minute release briefing around a decision
- Trace every number in a briefing to the scorecard
- Answer a board challenge with evidence and a condition

#### [day4#five-minutes] Five minutes, in the order a board decides

*The structure*

1. **Decision** what you ask them to approve
2. **Evidence** what was measured, on what
3. **Uncertainty** the intervals that matter
4. **Risk and cost** who, how much, how sure; per success
5. **Conditions** what protects whom, until when

#### [day4#saying-intervals] Say what an interval allows at both ends

*Out loud*

- **Avoid.** "Priority care is down 6.3 points, but it's not statistically significant."
- **Say.** "We have only 53 items for them. The result is somewhere between a drop of 15 points and a gain of 2. We cannot say they are worse off, and we cannot rule out that they are much worse off."

#### [day4#number-trace] Every number said must be on the page the board holds

*Lab 4.4, step 3*

```python
# file: trace
untraced(briefing, scorecard)
# ['547']
```

"Take the gain for the 547 other items' worth of customers." It is 600 minus 53, so it looked safe. It is not on the page, and it says nothing about customers: items are test questions, not people. Drop it; do not add it to the page.

#### [day4#challenges] Answer a challenge: agree with what is true, give the number, end on the condition

*Lab 4.4, step 4*

**Data protection officer:** Priority-care customers are the most vulnerable. Is any drop for them acceptable?

**Analyst:** No drop is acceptable without evidence, and that is why we do not ask you to accept one. The estimate is −6.3, the interval −15.2 to +2.1. Under the condition they keep the current model until 150 more items are evaluated.

#### [day4#checkpoint-4] "Why not wait for more data?"

*Checkpoint*

**Question:** The chair asks why Rafid 3.2 should not wait until the Arabic priority-care slice has more items. Which answer serves the board best?

- A. "The overall result is clear, so the slice does not matter."
- B. "You are right; we will come back next quarter."
- C. "Waiting holds back +3.2 points for everyone; the condition keeps that group on the current model while we collect 150 more items."
- D. "The bootstrap resamples documents, so the interval is conservative."

#### [day4#lab-4-4] Five minutes before the board

Lab 4.4 · 25 min

Present the Rafid 3.2 upgrade in five minutes to a mock board: a briefing whose every number traces to the scorecard, a recommendation with conditions, and answers to two challenges.

[D4_4_board_briefing.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D4_4_board_briefing.ipynb)

- [ ] Read the scorecard and the two challenges (3 min)
- [ ] Write the briefing (8 min)
- [ ] Check its length and its numbers (4 min)
- [ ] Answer the two challenges (5 min)
- [ ] Present to the board (5 min)
- [ ] ✱ Stretch: Brief the same decision for the customer channels team

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Gates follow the change.** Class times tier, plus the class's own checks; exceptions expire.
- **Monitoring feeds the suite.** Slices, an alert rule with owners, and incidents turned into cases; stale cases removed.
- **One page, five minutes.** Decision first, intervals at both ends, every number on the page.

#### [day4#next] Capstone: your evaluation programme, defended

*Next*

Before the capstone: your repository with the tiering and evidence matrix, the analysis notebook, the criteria with their back-test, the monitoring plan and the one-page scorecard. On the day: a ten-minute briefing, then ten minutes with a release candidate the panel brings.
