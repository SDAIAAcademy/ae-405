---
course: "Evaluation Programmes and Release Decisions"
code: "AE-405"
version: "2027.1.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-405/slides/day1.html"
---

# Evaluation Programmes and Release Decisions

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
