---
course: "Evaluation Programmes and Release Decisions"
code: "AE-405"
version: "2027.1.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-405/"
---

# Evaluation Programmes and Release Decisions

Decide when an AI system is good enough to release, with evidence tiered by risk and uncertainty a board can act on

Participants design how an organisation decides that an AI system is good enough to release, and how it keeps knowing afterwards. For the fictional Wadi Noor Utilities (a bilingual customer assistant, a complaint-triage classifier, a meter-anomaly model and an internal coding agent) they tier systems by risk, report results with clustered, paired and grader-corrected uncertainty, audit a public benchmark before it informs a model choice, write and back-test release criteria, turn incidents into regression cases and brief a mock board. All logs, traces and incidents are synthetic. Single-system gates are AE-303; service objectives are AE-403.

- **Audience:** Specialists. Engineers who have completed the level 300 core and the practicum, or can show equivalent work: an AI system they built, operated and defended in review.
- **Prerequisites:** AE-303 Evaluation-Driven Development for Language Model Applications; AE-305 Operating Machine Learning and Language Model Systems; Computes a bootstrap interval and a paired difference in Python; Has maintained an evaluation suite or release gate for a deployed system
- **Case study:** Wadi Noor Utilities: Wadi Noor Utilities is a fictional water and electricity utility with four AI systems: Rafid, a bilingual customer assistant; Fariz, a complaint-triage classifier; Raqeeb, a meter-anomaly model; and Bannaa, an internal coding agent. Participants build its evaluation programme for the release board: an inventory and risk tiers, item-level statistics, an audit of a public benchmark slice, release criteria and their back-test, monitoring that turns incidents into regression cases, and a scorecard and briefing. Every log, trace, incident and model output is synthetic and generated with a fixed seed; the one public item set is 40 questions of MMLU-Redux (CC BY 4.0).

## Outcomes

- LO1 (Applied): Compute clustered, paired and grader-corrected intervals for evaluation results and the number of items needed to detect a stated effect, given item-level logs with five samples per item for two configurations and a grader with measured error rates
- LO2 (Performance): Design a risk-tiered evaluation programme that states the evidence each tier needs before and after release, given an inventory of twelve synthetic systems scored with the national likelihood and impact matrix
- LO3 (Performance): Audit a public benchmark for construct validity, label errors, contamination signals and sensitivity to harness and token budget, given a 40-item benchmark slice and two harness configurations
- LO4 (Performance): Specify blocking and advisory release criteria with non-inferiority margins and back-test them against history, given results for eight past release candidates, one of them inside the noise floor
- LO5 (Performance): Design post-release monitoring that grades sampled production traffic and turns incidents into regression cases, given synthetic production traces with a seeded drift
- LO6 (Performance): Defend a release recommendation with its uncertainty, residual risk and cost before a decision board, given a model upgrade with mixed results across languages and customer groups

## Day 1: Evaluation as a system

An inventory, a tier rule from the national matrix, the evidence each tier needs, and one registry for every golden set

#### [day1#title] Evaluation as a system

*SDAIA Academy · Evaluation Programmes and Release Decisions*

Day 1: An inventory, a tier rule from the national matrix, the evidence each tier needs, and one registry for every golden set

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-405

#### [day1#agenda] Evaluation as a system

*Today*

- **Session 1 · An inventory comes before a suite**: Why an evaluation programme starts with a list of systems, owners and change rates, not with a suite
- **Session 2 · Tiering by impact, autonomy and reach**: Likelihood and impact on the national four-level scales, and a tier rule that adds autonomy and reach
- **Session 3 · The evidence each tier needs**: An evidence matrix: which evidence each tier needs before release and after it, written so a second reviewer reaches the same result
- **Session 4 · A shared harness and dataset registry**: One harness for every system, and a registry record for every golden set: version, owner, licence, language mix, leakage

#### [day1#setup-check] One notebook proves your setup

*Before the first lab*

- **Colab.** Open `00_setup_check.ipynb` from the course page and run every cell. Its first cell clones the course repository.
- **A laptop.** `uv sync` in `labs/`, then `uv run jupyter lab`. A laptop processor is enough; nothing downloads a model.

> **No key needed.** Fourteen labs are plain code on supplied data. Labs 3.2 and 4.2 call a free hosted model if you set one, and a scripted stand-in otherwise.

> **Quick mode.** `WN_QUICK=1` uses fewer bootstrap draws when time is short.

#### [day1#case-wadi-noor] Wadi Noor Utilities has four AI systems and no programme

*The case for four days*

- **Rafid.** Bilingual customer assistant: bills, tariffs, outages. 180,000 conversations a month.
- **Fariz.** Complaint triage: six queues, and leaks go to the emergency desk.
- **Raqeeb.** Meter anomalies: a flag holds the bill and books a field visit.
- **Bannaa.** Internal coding agent: pull requests on 14 repositories.

You are the evaluation analyst in the new evaluation office. The chief risk officer chairs the release board you brief on Day 4.

### Session 1: An inventory comes before a suite

#### [day1#s1] An inventory comes before a suite

*Session 1*

- Explain what an evaluation programme decides that a single suite cannot
- Reconcile inconsistent records into one inventory row per system
- Identify the evidence a system lacks against a stated baseline

#### [day1#programme-not-suite] A suite answers "how good is it"; a programme answers "is it good enough to release"

*What a programme decides*

|  | An evaluation suite | An evaluation programme |
| --- | --- | --- |
| Scope | one system | every system the organisation runs |
| Question | how well does it do these tasks | what evidence is enough, for which risk |
| Owner | the system's team | an office that answers to a board |
| Output | scores | tiers, criteria, decisions, a record of why |

#### [day1#inventory-first] You cannot tier, gate or monitor a system nobody has listed

*Order of work*

1. **1 · Inventory** every system, owner, user, change rate
2. **2 · Tier** likelihood, impact, autonomy, reach
3. **3 · Evidence** what each tier needs
4. **4 · Gate and watch** criteria, monitoring, board

> **What goes wrong.** Teams start at step 4 for the system they know best. The system nobody listed is the one that changes eleven times a quarter with no evidence at all.

#### [day1#inventory-fields] Six fields decide how much evaluation a system needs

*One row per system*

- **Owner.** A named person who answers for it today, not the one who bought it.
- **Users and reach.** Who is affected, and how many a month.
- **Autonomy.** Suggests, acts with review, or acts alone.
- **Change rate.** Changes in the last 90 days, by class.
- **Languages and groups.** Which slices its results must be reported on.
- **Evidence on record.** What exists, and whether it is newer than the last change.

#### [day1#three-sources-disagree] Procurement, IT and the teams describe three different estates

*Lab 1.1 data*

| Source | Fariz is called | Raqeeb's owner | Bannaa |
| --- | --- | --- | --- |
| Procurement register | Complaint Router v2 | someone who left in 2026 | "Developer tools API subscription" |
| IT asset list | FARIZ-PROD | (team only) | *absent* |
| Team survey | the complaint router | Metering analytics lead | coding agent, 22 developers |

An alias table turns eleven names into four systems. A name it cannot map is a question for an owner.

#### [day1#change-rate-load] The system with no evidence changes most often

*Lab 1.1 result*

| Item | Value |
| --- | --- |
| Bannaa | 11 changes |
| Rafid | 7 |
| Raqeeb | 3 |
| Fariz | 1 |

Changes in the 90 days to 2026-11-01, from the change log (Lab 1.1, synthetic).

#### [day1#evidence-gaps] Evidence older than the last change is not evidence about production

*Lab 1.1 result*

| System | Capability | Regression | Subgroup | Monitoring |
| --- | --- | --- | --- | --- |
| Rafid | yes | yes | *English only* | yes |
| Fariz | 2025 vendor test | *none* | *none* | *none* |
| Raqeeb | yes | *June; retrained since* | n/a | yes |
| Bannaa | *none* | *none* | n/a | *none* |

#### [day1#checkpoint-1] A strong score and no owner

*Checkpoint*

**Question:** A team shows you a meter-anomaly model with a 94% capability score from June. Its listed owner left in July and it was retrained in October. What goes into the inventory row?

- A. The 94% score, marked as current evidence
- B. The current owner from the team, and regression marked missing since the October retrain
- C. The owner from the procurement register, and the score as it stands
- D. Nothing until the team sends a complete record

#### [day1#lab-1-1] An inventory of four systems

Lab 1.1 · 25 min

Reconcile the procurement register, the IT asset list and a team survey into one row per Wadi Noor system, with owners, users, reach and change rate, and mark the evidence each lacks.

[D1_1_inventory.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D1_1_inventory.ipynb)

- [ ] Read the three exports (4 min)
- [ ] One row per system: an alias table (7 min)
- [ ] Owners, users, reach and change rate (5 min)
- [ ] The evidence each system lacks (6 min)
- [ ] The gap table for the head of the evaluation office (3 min)
- [ ] ✱ Stretch: Estimate the evaluation load of a quarter

### Session 2: Tiering by impact, autonomy and reach

#### [day1#s2] Tiering by impact, autonomy and reach

*Session 2*

- Rate a system's likelihood and impact on the national four-level scales
- Apply a tier rule that adds autonomy and reach to the national risk level
- Resolve a rating disagreement by the fact that decides it

#### [day1#national-framework] Identify, assess, treat, monitor: tiering is the assessment step

*National AI Risk Management Framework*

1. **Identify** the risks in context
2. **Assess** likelihood and impact
3. **Treat** controls proportionate to the level
4. **Monitor** and review

SDAIA issued the framework in April 2026 as advisory guidance for government and private entities. An evaluation programme is one of the treatments, and its monitoring feeds the last step.

#### [day1#likelihood-scale] Four levels of likelihood, judged from exposure, controls, ease and precedent

*The framework's likelihood scale*

| Level | Meaning |
| --- | --- |
| 1 rare | very unlikely to happen |
| 2 unlikely | possible, not expected in normal use |
| 3 likely | a real possibility given the system and its use |
| 4 almost certain | expected unless effective controls exist |

- **Exposure** up, likelihood up
- **Preventive controls** stronger, likelihood down
- **Ease** of the failure up, likelihood up
- **Precedents** in the entity or sector, likelihood up

#### [day1#impact-scale] Four levels of impact, judged from severity, scale, sensitivity and recovery

*The framework's impact scale*

| Level | Meaning |
| --- | --- |
| 1 low | limited, local, quickly contained |
| 2 medium | noticeable but limited in scope, containable |
| 3 high | significant, needs a clear organisational response |
| 4 catastrophic | severe and wide, possibly irreversible |

> **Catastrophic is for extremes.** The framework reserves it for cases such as direct threats to human safety, denial of vital services that cannot easily be restored, or large leaks of highly sensitive data such as health data.

#### [day1#level-and-bands] Level is likelihood times impact, from 1 to 16, in four bands

*Risk level*

| Likelihood \ Impact | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 4 almost certain | 4 | 8 | 12 | 16 |
| 3 likely | 3 | 6 | 9 | 12 |
| 2 unlikely | 2 | 4 | 6 | 8 |
| 1 rare | 1 | 2 | 3 | 4 |

| Band | Level | Evaluation tier here |
| --- | --- | --- |
| Low | 1 to 2 | Tier 3 |
| Medium | 3 to 6 | Tier 2 |
| High | 8 to 12 | Tier 1 |
| Catastrophic | 16 | Tier 1 |

#### [day1#autonomy-reach] A system that acts alone on many people moves up one tier

*The office's own rule*

- **Fariz.** Likelihood 2, impact 3: level 6, medium, Tier 2. It routes 25,000 complaints a month with nobody checking: Tier 1.
- **Raqeeb.** Also level 6. An analyst confirms every hold within a day: stays Tier 2.

> **Say whose rule it is.** The national matrix sets the level. Autonomy and reach are the evaluation office's addition, with a threshold of 10,000 people a month. A rationale that hides that is not one a second reviewer can apply.

#### [day1#twelve-tiers] Four of twelve systems need Tier 1 evidence

*Lab 1.2 reference*

| Tier 1 | Tier 2 | Tier 3 |
| --- | --- | --- |
| Rafid (9) | Raqeeb (6), Bannaa (6) | Meeting summariser (2) |
| Fariz (6, acts alone at reach) | Outage notice drafter (4), field routes (4) | Supplier invoice reader (2) |
| Priority-care eligibility (9) | Call transcription (3), CV screener (6) |  |
| Pump schedule forecaster (8) |  |  |

Risk level in brackets. The evaluation office's reference ratings (synthetic).

#### [day1#disagreement-is-data] A disagreement is settled by a fact in the description, not by seniority

*Two readers, one description*

- **S07 Priority-care eligibility.** Neighbour: impact 2, "a case officer approves". You: impact 3. Deciding fact: "Health data", and approvals of 92% within a minute are weak control.
- **S10 Call transcription.** Neighbour: likelihood 2. You: 3. Deciding fact: three precedents last year and "the vendor changes the model without notice".

Each resolution names the system, both ratings, the quoted fact and the agreed rating. The lab checks that the fact is quoted from the description.

#### [day1#checkpoint-2] Two reviewers, two impacts

*Checkpoint*

**Question:** You rate a CV screener's impact 3; your neighbour rates it 2 because "recruiters make the final decision". Which settles it?

- A. The rating of the more senior reviewer
- B. The mean, rounded up to 3
- C. Recruiters decide, so impact is 2
- D. The description's facts: employment decisions on personal data, and recruiters only see the top 30

#### [day1#lab-1-2] Twelve systems, one matrix

Lab 1.2 · 25 min

Rate twelve Wadi Noor systems on the national likelihood and impact scales, apply the evaluation office's tier rule, compare with a neighbour and settle two disagreements in writing.

[D1_2_tiering.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D1_2_tiering.ipynb)

- [ ] Read the twelve descriptions (5 min)
- [ ] Rate likelihood and impact (8 min)
- [ ] The tier rule: level, band, then autonomy and reach (4 min)
- [ ] Compare with a neighbour (4 min)
- [ ] Two disagreements resolved in writing (4 min)
- [ ] ✱ Stretch: Move the reach threshold and see who changes tier

### Session 3: The evidence each tier needs

#### [day1#s3] The evidence each tier needs

*Session 3*

- Name the evidence types a release decision draws on, before and after release
- Write an evidence matrix that keeps four consistency rules
- Apply the matrix to new systems with the same result as a second reviewer

#### [day1#evidence-types] Six kinds of evidence, each answering a different question

*What a release decision draws on*

- **Capability.** Does it do the task, on a frozen golden set?
- **Regression.** Did anything that worked break?
- **Adversarial.** Misuse, injection, unsafe requests.
- **Subgroup.** Results by language and customer group.
- **Human review.** People grade what graders cannot.
- **Monitoring.** A production signal with an owner.

#### [day1#before-after] Some evidence is collected before release, some only exists after it

*Two phases*

| Evidence | Before release | After release |
| --- | --- | --- |
| Capability | a golden set, frozen and registered | a periodic re-run |
| Regression | the suite on the candidate | the suite on every change |
| Adversarial | known attacks | new attacks from incidents |
| Subgroup | slices of every result | the same slices in monitoring |
| Human review | a graded sample | a sampled review queue |
| Monitoring | (the plan only) | signals, thresholds, owners |

#### [day1#matrix-shape] Each tier adds evidence to the one below it

*Lab 1.3 reference*

| Evidence | Tier 3 | Tier 2 | Tier 1 |
| --- | --- | --- | --- |
| Capability | required before | required, re-run after | required, re-run after |
| Regression | required | required | required |
| Adversarial | none | required before | required before and after |
| Subgroup | required before | required before | required before and after |
| Human review | none | none | required before and after |
| Monitoring | advisory | required after | required after |

#### [day1#four-rules] Four rules a validator can check

*What makes a matrix defensible*

- **1 · Monotone.** Whatever a tier requires, every higher tier requires.
- **2 · Human review.** Tier 1 requires it before and after release.
- **3 · Slices.** Every tier reports Arabic, English and customer groups before release.
- **4 · Sizes.** The smallest capability set never shrinks as the tier rises: 400, 200, 100 here.

#### [day1#matrix-applied] Applied to the four systems, the matrix turns tiers into a work list

*Lab 1.3 result*

| System | Tier | Missing before its next release |
| --- | --- | --- |
| Rafid | 1 | adversarial, human review, Arabic slices |
| Fariz | 1 | adversarial, human review, regression, slices |
| Raqeeb | 2 | adversarial |
| Bannaa | 2 | adversarial, capability, regression |

#### [day1#second-reviewer] A rule is a rule when someone else applies it and gets your answer

*The evidence for outcome LO2*

- **S13 Outage voice line.** Arabic and English, acts alone, 20,000 calls a month in summer. Level 9: Tier 1. Needs adversarial, capability, human review, regression, subgroup.
- **S14 Policy search.** Staff only, shows the passage it found. Level 2: Tier 3. Needs capability, regression, subgroup.

The second reviewer classified both before the lab. Your tier rule and matrix must reproduce both results exactly.

#### [day1#checkpoint-3] Skip the slices?

*Checkpoint*

**Question:** The owner of a Tier 3 bilingual policy search asks to skip subgroup slices "because it is low risk". What does the matrix say?

- A. No: every tier reports Arabic and English slices before release
- B. Yes: Tier 3 needs only capability and regression
- C. Yes, if the owner signs an exception
- D. Only after release, in monitoring

#### [day1#lab-1-3] An evidence matrix a second reviewer can apply

Lab 1.3 · 25 min

Write the evidence matrix for three tiers, from capability tests to human review, validate it against four rules, and apply it to the four systems and to two new ones a second reviewer has classified.

[D1_3_evidence_matrix.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D1_3_evidence_matrix.ipynb)

- [ ] Evidence types and the two phases (3 min)
- [ ] Write the matrix for three tiers (8 min)
- [ ] Validate it against four rules (5 min)
- [ ] Apply it to the four systems (5 min)
- [ ] Two new systems against a second reviewer (4 min)
- [ ] ✱ Stretch: Minimum sizes that grow with the tier

### Session 4: A shared harness and dataset registry

#### [day1#s4] A shared harness and dataset registry

*Session 4*

- Explain why a shared harness needs a dataset registry
- Version a dataset by its content and report its language mix
- Detect leakage of golden items into training data and prompts

#### [day1#shared-harness] Four systems with four harnesses give four kinds of number nobody can compare

*One harness, many systems*

- The same **item-level log** format for every run: item, sample, configuration, result
- The same **grader records**: prompt version, model, measured error rates
- The same **dataset registry**: every result names a registered set by version
- One place to change a statistic, so every report changes together

- **At Wadi Noor.** The platform engineer runs the shared harness. From next month a suite runs only on a registered dataset.

#### [day1#registry-record] A registry record says what a result on that set can and cannot claim

*The dataset registry*

```json
// file: registry.json
{"name": "fariz_golden", "version": "d0a55eb2635d",
 "owner": "Complaints operations lead",
 "licence": "internal for 340 items; vendor_pack_2025, 60 items: unknown",
 "items": 400, "language_mix": {"ar": 0.6, "en": 0.4},
 "leakage": {"against": "fariz_train.jsonl",
             "method": "normalised exact match", "hits": 23},
 "status": "blocked: 23 items leaked into training; licence of 60 vendor items unknown"}
```

#### [day1#content-version] A version is a hash of the items, sorted, so anyone can recompute it

*Version by content*

- **Same content, same version.** Reordering the file changes nothing.
- **One item removed, a new version.** A changed set cannot hide behind an old name.

> **Why not "v2"?** A name is a promise someone has to keep. A hash is checked by the harness on every run, and a result that names it can be traced to its exact items years later.

#### [day1#leakage-training] Exact matching found no leaked complaints; normalising found 23

*Lab 1.4 result*

**0 → 23** golden complaints also in the training data, before and after normalising

- Copies differ by punctuation, case, spacing and Arabic tatweel
- A leaked item measures memory, not skill
- 23 of 400 is 6%: enough to move a release decision

#### [day1#leakage-prompt] Four of Rafid's golden questions are worked examples in its own prompt

*Leakage is not only training data*

**System prompt, example 2:** Customer: Can I pay my bill in instalments? (account 7155431)

**Golden set, RG-0089 (weak example):** Can I pay my bill in instalments? (account 7155431)

> **Where else to look.** Few-shot examples, retrieval indexes, the grader's own prompt, and documents a vendor fine-tuned on. Each is a place a golden item can already sit.

#### [day1#licence-and-mix] Licence and language mix decide what you may claim and publish

*Two fields people skip*

- **Licence.** 60 of Fariz's items came from a vendor pack with no known licence. Until it is known they stay out of any published capstone.
- **Language mix.** Fariz's set is 60% Arabic; Rafid's 47%. A result's claims about Arabic users rest on those shares, not on the overall score.

#### [day1#checkpoint-4] A clean set with a dirty prompt

*Checkpoint*

**Question:** Rafid's golden set has no overlap with any training data, but four of its questions are worked examples in the system prompt. What should the registry record say?

- A. Approved: no leakage into training
- B. Approved, with a note on the four items
- C. Blocked until the four items leave the set and a new version is recorded
- D. Blocked until the examples leave the prompt

#### [day1#lab-1-4] Two golden sets in the registry

Lab 1.4 · 25 min

Register Fariz's complaint set and Rafid's question set with a content version, owner, licence and language mix, and find the 23 complaints that leaked into training and the four questions in the prompt.

[D1_4_dataset_registry.ipynb](https://sdaiaacademy.github.io/ae-405/labs/D1_4_dataset_registry.ipynb)

- [ ] What a registry record holds (3 min)
- [ ] A version from the content, and the language mix (5 min)
- [ ] Leakage into the training data (7 min)
- [ ] Leakage into the prompt (4 min)
- [ ] Two records, validated (6 min)
- [ ] ✱ Stretch: A record for the grader

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **List before you test.** One row per system with today's owner and its change rate. The unlisted system is the risky one.
- **Tier by stated rules.** The national level, then your own rule for autonomy and reach, written so a second reviewer gets your answer.
- **Register every set.** A content version, an owner, a licence, a language mix and a leakage check, or no result on it counts.

#### [day1#next] Day 2: Statistics of evaluations

*Next*

Tomorrow you compute intervals by hand before code, without AI assistance. Bring a calculator or use the one on your laptop, and refresh how a standard error and a bootstrap interval are computed.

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

## Capstone: Capstone project presentations

An evaluation programme for Wadi Noor or an anonymised system of your own, defended before a panel that brings a new release candidate

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Evaluation Programmes and Release Decisions*

Capstone: An evaluation programme for Wadi Noor or an anonymised system of your own, defended before a panel that brings a new release candidate

AI Engineering Track · 4 teaching days + capstone day · 10 min talk and demo · 10 min Q&A · AE-405

#### [capstone#agenda] Finish, publish, defend

*Capstone*

- **Morning · finish**: Re-run the analysis from a clean clone, check every number in the README against a committed file, rehearse the briefing
- **Deadline · publish**: The public repository, with results, run logs and transcripts committed
- **Afternoon · defend**: Ten minutes of briefing, then ten minutes on a candidate the panel brings

#### [capstone#the-brief] An evaluation programme for one system, with measured results

*What you submit*

- **Tiering** on the national scales, the tier and its evidence matrix, gates by class of change
- **Analysis notebook:** clustered, paired and grader-corrected intervals, and a follow-up sample size
- **Criteria file** with its back-test and the noise floor
- **Monitoring plan** with owners, an alert rule and regression cases
- **One-page scorecard**

- **Which system.** One of Wadi Noor's four, on the course data, or an anonymised system from your work with synthetic data of the same shape. No personal data.

#### [capstone#what-panel-checks] Every number in the README is backed by a committed file

*Measured, not planned*

| Part | The panel looks for |
| --- | --- |
| Statistics | the design effect stated; the paired interval narrower than the unpaired one, and why |
| Criteria | a date before the results; margins above the A/A noise floor, or a reason they are not |
| Back-test | every false block and false pass explained; unknown outcomes called unknown |
| Monitoring | an owner and an action for each signal; regression cases with provenance |
| Scorecard | intervals on every row, residual risk naming who, cost per successful task, limits |

#### [capstone#rubric] The rubric

*How the repository is scored*

| Item | Value |
| --- | --- |
| Tiering | 20% |
| Statistics | 25% |
| Release criteria and back-test | 25% |
| Monitoring | 15% |
| Scorecard | 15% |

> **Pass:** 70% overall, and at least 60% on this rubric. The repository is 60% of the result, the defence 20%, the supervised check 20%.

#### [capstone#format] Twenty minutes: ten of briefing, ten on the panel's candidate

*The defence*

- **10 min · the briefing.** Your programme, then your own scorecard briefed as on Day 4: decision first.
- **5 min · the re-run.** The panel hands you item-level results for a new candidate. Run your analysis on them.
- **5 min · the verdict.** Apply your criteria and give the decision, its reasons and any condition.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | System |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rehearse the briefing once, and run your notebook on the rehearsal candidate from a clean clone.

#### [capstone#now-presenting] Now defending

*Now defending*

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several programmes got right.
- **Common gaps.** What most programmes would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Your programme stays yours:** run its back-test again when the next candidate arrives, and keep the noise floor below the margin
- **The follow-up task:** within four weeks, apply one part of the programme to a system you run, and report it to the Academy as agreed at enrolment
- **Next Academy course:** AE-403, for service objectives, canary releases and rollback

#### [capstone#thanks] Thank you

*SDAIA Academy*

Evaluation Programmes and Release Decisions
