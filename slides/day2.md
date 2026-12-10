---
course: "Evaluation Programmes and Release Decisions"
code: "AE-405"
version: "2027.1.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-405/slides/day2.html"
---

# Evaluation Programmes and Release Decisions

## Day 2: Statistics of evaluations

Items as a sample, repeated trials, paired comparisons with power, and graders with measured error

#### [day2#title] Statistics of evaluations

*SDAIA Academy · Evaluation Programmes and Release Decisions*

Day 2: Items as a sample, repeated trials, paired comparisons with power, and graders with measured error

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-405

#### [day2#agenda] Statistics of evaluations

*Today*

- **Session 1 · Items are a sample**: An evaluation is a sample of items; items that share a source are not independent, and the interval must say so
- **Session 2 · Repeated trials**: Five samples per item: what varies within an item, what varies between items, and what more samples buy
- **Session 3 · Paired comparisons and power**: Compare two configurations on the same items, and size the next evaluation for the effect that matters
- **Session 4 · Graders are instruments**: A model grader is an instrument with sensitivity and specificity; correct the pass rate and carry the uncertainty

#### [day2#review-day1] Which evidence does the matrix ask for?

*Review of Day 1*

**Question:** A new system is rated likelihood 3 and impact 3, serves Arabic and English, and acts with review on 2,000 people a month. What must it have before release?

- A. Capability, regression, adversarial and subgroup results
- B. Capability and regression only, because its reach is small
- C. Capability, regression, adversarial, subgroup results and human review
- D. All six kinds, including monitoring

### Session 1: Items are a sample

#### [day2#s1] Items are a sample

*Session 1*

- Explain an evaluation score as an estimate from a sample of items
- Compute naive and clustered standard errors by hand and in code
- Report an interval at the level the items were drawn

#### [day2#evals-are-samples] A suite is a sample from the questions customers could ask

*The super-population view*

- The score you want is the pass rate on **all** questions of that kind, which nobody can run
- The suite's score is an **estimate** of it, from 420 drawn questions
- Draw another 420 and the score moves: that movement is the standard error
- An interval states how far the next draw could plausibly land

- **Rafid, configuration A.** 420 items from 60 documents, five samples each: 78.1% of items pass.

#### [day2#naive-se] The naive interval assumes every item is an independent draw

*The textbook interval*

```python
# file: naive
se = scores.std(ddof=1) / sqrt(n)
ci = mean ± 1.96 * se
```

**75.8% to 80.5%** Rafid A, naive 95% interval: standard error 0.0118 on 420 item means

#### [day2#clusters-break-it] Questions written from one document pass and fail together

*Why independence fails*

- **A hard document.** A confusing tariff section: every question from it is harder.
- **A retrieval gap.** A section the index splits badly: all its questions fail at once.
- **A template.** Ten variants of one question measure one thing ten times.

The suite has 420 questions but only 60 independent sources of difficulty. The interval must be computed at the level the items were drawn.

#### [day2#clustered-formula] Sum the residuals inside each document before you square them

*The clustered standard error*

```python
# file: clustered
r = scores - scores.mean()
per_doc = r.groupby(doc).sum()          # residuals that move together add up
se_clustered = sqrt((per_doc ** 2).sum()) / n
design_effect = (se_clustered / se_naive) ** 2
```

> **By hand, five items.** D1: 1.0, 0.8, 1.0; D2: 0.2, 0.4. Mean 0.68. Naive SE 0.1625. Residual sums +0.76 and -0.76, so the clustered SE is √(2 × 0.76²) / 5 = 0.2150.

#### [day2#twice-as-wide] Clustered by document, Rafid's interval is twice as wide

*Lab 2.1 result*

| Item | Value |
| --- | --- |
| Naive SE | 0.0118 |
| Clustered SE | 0.0254 |

- **2.1×** wider
- **4.6** design effect
- **91** effective independent items, of 420

#### [day2#report-sentence-1] One sentence carries the estimate, the interval and how it was computed

*What goes in the report*

> Rafid (configuration A) passes 78.1% of 420 items (95% interval 73.2% to 83.1%, clustered by 60 source documents); Arabic 72.3%, English 82.8%.

- Name the clustering: a reader cannot check an interval whose method is hidden
- Slice by language every time: the Arabic interval (67.2% to 77.5%) barely overlaps the English one (77.2% to 88.5%)

#### [day2#checkpoint-1] Sixty documents, four hundred questions

*Checkpoint*

**Question:** A suite has 400 questions written from 60 policy documents, about seven per document. Which interval should the report show?

- A. A clustered interval by document, named as such
- B. The naive interval on the 400 question scores
- C. An interval on the 60 document means, as if they were 60 items
- D. The naive interval on all the samples, five per question

#### [day2#lab-2-1] Naive and clustered errors

Lab 2.1 · 25 min

Compute naive and clustered standard errors on Rafid's item-level results, by hand on a small case and in code on 420 items from 60 source documents, overall and by language.

[D2_1_clustered_errors.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D2_1_clustered_errors.ipynb)

- [ ] Item means from five samples (4 min)
- [ ] By hand: five items in two documents (5 min)
- [ ] Naive standard error and interval (4 min)
- [ ] Clustered standard error and design effect (7 min)
- [ ] By language, and the sentence for the report (5 min)
- [ ] ✱ Stretch: Clustered bootstrap against the formula

### Session 2: Repeated trials

#### [day2#s2] Repeated trials

*Session 2*

- Decompose evaluation variance into within-item and between-item parts
- Report success in every trial and in any trial with intervals
- Decide between more samples per item and more items

#### [day2#two-variances] A single answer varies for two reasons: the question, and the draw

*Asking again*

- **Between items.** Some questions are harder than others. More samples of the same questions never reduce this part.
- **Within an item.** The same question, asked again at the same settings, gets a different answer. Averaging k samples divides it by k.

```python
# file: decompose
within  = S.var(axis=1, ddof=1).mean()          # five samples per item
between = S.mean(axis=1).var(ddof=1) - within / k
var_of_suite_mean = (between + within / k) / n
```

#### [day2#mostly-within] 82% of the variance of a single answer comes from asking again

*Lab 2.2 result*

| Item | Value |
| --- | --- |
| Within an item | 0.140 |
| Between items | 0.031 |

A suite run once would mix a large share of draw-to-draw noise into every item's score. Five samples per item divide that share by five.

#### [day2#every-any] Passing in every trial and in any trial answer different questions

*Two claims from the same samples*

| Claim | Rafid A | 95% interval | The question it answers |
| --- | --- | --- | --- |
| One sample | 78.1% | 73.2% to 83.0% | how often an answer is right |
| Every trial of five | 43.1% | 33.5% to 53.5% | can a customer rely on it |
| Any trial of five | 99.3% | 98.5% to 100% | can it ever do the task |

Lab 2.2, intervals resampling documents. pass^5 and pass@5 are recapped from AE-303.

#### [day2#samples-or-items] Past five samples, new items buy more precision per call

*Lab 2.2 result*

| Items | Samples | Calls | Standard error |
| --- | --- | --- | --- |
| 420 | 1 | 420 | 0.0202 |
| 420 | 5 | 2,100 | 0.0118 |
| 2,100 | 1 | 2,100 | 0.0090 |
| 420 | 20 | 8,400 | 0.0095 |
| 840 | 5 | 4,200 | 0.0084 |

#### [day2#flaky-items] Items that pass two or three times out of five point at their documents

*What the samples also tell you*

**117** flaky items of 420; one document holds 15 of them

- A vague reference answer the grader cannot judge consistently
- A tariff section that retrieval finds only sometimes
- A genuinely ambiguous question that should leave the golden set

#### [day2#checkpoint-2] Twenty samples per item?

*Checkpoint*

**Question:** A colleague proposes running every Rafid item 20 times instead of 5 to tighten the interval. Within-item variance is 0.140 and between-item 0.031. What do you advise?

- A. Do it: four times the samples halves the standard error
- B. Drop to one sample and spend the calls on items
- C. Keep five, but lower the temperature to zero
- D. Keep five and add items from new documents

#### [day2#lab-2-2] Five samples per item

Lab 2.2 · 25 min

Decompose the variance of Rafid's results over five samples per item, report success in every trial and in any trial with intervals, and see what more samples or more items would buy.

[D2_2_repeated_trials.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D2_2_repeated_trials.ipynb)

- [ ] Within-item and between-item variance (7 min)
- [ ] Success in every trial and in any trial (6 min)
- [ ] Intervals for both, resampling documents (5 min)
- [ ] More samples or more items (5 min)
- [ ] The sentence for the report (2 min)
- [ ] ✱ Stretch: Which items are flaky?

### Session 3: Paired comparisons and power

#### [day2#s3] Paired comparisons and power

*Session 3*

- Explain why a paired comparison is more precise than an unpaired one
- Compute a paired difference with a clustered bootstrap interval
- Size a follow-up evaluation for a stated minimum effect

#### [day2#pairing] Run both on the same items, and compare item by item

*Comparing two configurations*

1. **1 · Same items** A and B answer all 420
2. **2 · Item differences** d = B − A, per item
3. **3 · Resample documents** the mean of d, many times
4. **4 · Interval** 2.5% and 97.5% of the draws

> **Recap from AE-303.** You ran a paired bootstrap there on items. New here: resampling clusters, the size of the next evaluation, and why the unpaired interval misleads.

#### [day2#paired-vs-unpaired] Paired, B is better; unpaired, the same data cannot tell

*Lab 2.3 result*

| Method | B − A | 95% interval | Verdict |
| --- | --- | --- | --- |
| Paired, resampling documents | +3.9 points | +2.1 to +5.8 | B is better |
| Unpaired, resampling documents | +3.9 points | −2.5 to +10.5 | cannot tell |

The unpaired interval is 3.5 times wider. Same 420 items, same five samples, different question asked of them.

#### [day2#minimum-effect] Decide the smallest effect worth detecting, then size the sample for it

*Before the next evaluation*

- The **minimum effect** is a decision, not a statistic: the smallest change that would alter a release
- **α**, the false alarm rate you accept (5%, two-sided); **power**, the chance of detecting a real effect of that size (80%)
- The paired standard deviation **s_d** comes from a previous run, like this one
- The **design effect** from clustering multiplies the result; below 1, use 1

#### [day2#sample-size] n = (z₀.₉₇₅ + z₀.₈₀)² × s_d² ÷ δ² × max(1, deff)

*The formula, by hand*

- **Arabic follow-up.** (1.96 + 0.84)² × 0.244² ÷ 0.02² = 7.85 × 0.0595 ÷ 0.0004, about 1,170 items. Design effect below 1, so ×1.

**1,167 vs 188** Arabic items needed for a 2-point effect, against the Arabic items in today's suite

#### [day2#cheaper-follow-up] Three honest ways to shrink the follow-up

*When the answer is too expensive*

- **Shrink s_d.** More samples per item reduce the noise in each difference.
- **Raise δ.** If the board accepts that only a 3-point change matters, n falls to about 44%.
- **Spread the items.** Items from more documents keep the design effect near 1.

> **Not honest.** Running the small evaluation and calling an inconclusive result "no difference". Absence of evidence at 20% power is not evidence of absence.

#### [day2#checkpoint-3] Why is pairing narrower?

*Checkpoint*

**Question:** On the same 420 items, the paired interval for B − A is 3.5 times narrower than the unpaired one. Why?

- A. Pairing doubles the number of items
- B. Item difficulty is shared by A and B and cancels in each difference
- C. The unpaired method resamples items, not documents
- D. The paired estimate of B − A is larger

#### [day2#lab-2-3] Paired comparison and the next sample size

Lab 2.3 · 25 min

Compare Rafid's configurations A and B with a paired and an unpaired bootstrap over documents, then size an Arabic follow-up that can detect a two-point effect.

[D2_3_paired_power.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D2_3_paired_power.ipynb)

- [ ] Paired item differences (4 min)
- [ ] Paired bootstrap over documents (6 min)
- [ ] The unpaired interval, for contrast (4 min)
- [ ] Sample size for a two-point effect in Arabic (8 min)
- [ ] The sentence for the report (3 min)
- [ ] ✱ Stretch: Power of the evaluation that was run

### Session 4: Graders are instruments

#### [day2#s4] Graders are instruments

*Session 4*

- Explain why an observed pass rate from a grader is biased
- Correct a pass rate with measured sensitivity and specificity
- Carry the uncertainty of both data sets into the corrected interval

#### [day2#grader-instrument] A model grader has a sensitivity and a specificity, like any test

*The grader is part of the measurement*

|  | People pass it | People fail it |
| --- | --- | --- |
| Grader passes | true pass (sensitivity) | *false pass* (1 − specificity) |
| Grader fails | *false fail* (1 − sensitivity) | true fail (specificity) |

Recap from AE-303: calibrating a grader against people and correcting one pass rate. New here: the rates per language, and the calibration set's own uncertainty carried into every result.

#### [day2#lenient-on-arabic] The grader lets through a third of Arabic failures

*Lab 2.4 result*

| Language | Sensitivity | Specificity | Calibration items |
| --- | --- | --- | --- |
| English | 0.93 | 0.91 | 100 |
| Arabic | 0.91 | 0.64 | 100 |

> **What goes wrong.** One overall agreement figure hides this. Measure the rates per language, as every other result is sliced.

#### [day2#rogan-gladen] Solve the grader's mixing for the true pass rate

*Correcting the observed rate*

```python
# file: correction
# observed = sens * pi + (1 - spec) * (1 - pi)
pi = (observed + spec - 1) / (sens + spec - 1)
pi = min(1, max(0, pi))
```

- **Arabic, by hand.** (0.755 + 0.636 − 1) ÷ (0.910 + 0.636 − 1) = 0.391 ÷ 0.546 = 0.716

#### [day2#gap-reappears] The grader reports the languages as equal; corrected, English leads by eight points

*Lab 2.4 result*

| Language | Grader says | Corrected | 95% interval |
| --- | --- | --- | --- |
| Arabic | 75.5% | 71.6% | 52.8% to 87.4% |
| English | 75.9% | 80.0% | 71.4% to 89.4% |

October's 420 model-graded items and 200 calibration items, both bootstrapped (Lab 2.4, synthetic).

#### [day2#both-sources] Treat the grader's error rates as estimates, and the interval widens honestly

*Carrying the uncertainty through*

| Item | Value |
| --- | --- |
| Rates treated as exact | 61.8% to 81.2% |
| Calibration set resampled too | 52.8% to 87.4% |

For Arabic, 100 calibration items now dominate the uncertainty. The cheapest way to a narrower interval is more calibration items, not more evaluation items.

#### [day2#checkpoint-4] Eighty per cent, says the grader

*Checkpoint*

**Question:** A grader with sensitivity 0.90 and specificity 0.70 reports an 80% pass rate. What is the corrected pass rate?

- A. 80%
- B. 89%
- C. 83%
- D. 50%

#### [day2#lab-2-4] Correcting a grader

Lab 2.4 · 25 min

Measure the grader's sensitivity and specificity per language on 200 human-labelled items, correct October's model-graded pass rates, and bootstrap both sets for the interval.

[D2_4_grader_correction.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D2_4_grader_correction.ipynb)

- [ ] Sensitivity and specificity per language (6 min)
- [ ] By hand: the correction for Arabic (4 min)
- [ ] The corrected pass rate in code (4 min)
- [ ] An interval that includes the calibration set (8 min)
- [ ] The sentence for the report (3 min)
- [ ] ✱ Stretch: How many calibration items would halve the interval?

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Cluster at the draw.** Items that share a source share their luck. Rafid's interval was twice as wide as the naive one.
- **Pair, then size.** Compare on the same items, and size the next run for the effect that would change the decision.
- **Correct the grader.** Report the corrected rate with an interval that counts the calibration set.

#### [day2#next] Day 3: Benchmarks and release criteria

*Next*

Tomorrow a vendor quotes a public benchmark score, and you decide whether it means anything for Wadi Noor. Then you write release criteria and test them on history. Bring the paired interval: the criteria are built on it.
