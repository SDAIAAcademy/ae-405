---
course: "Evaluation Programmes and Release Decisions"
code: "AE-405"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-405/index.html"
---

# Evaluation Programmes and Release Decisions

برامج التقييم وقرارات الإطلاق

AI Engineering Track · 4 teaching days + capstone day · 26 hours · Level 400

Decide when an AI system is good enough to release, with evidence tiered by risk and uncertainty a board can act on

Participants design how an organisation decides that an AI system is good enough to release, and how it keeps knowing afterwards. For the fictional Wadi Noor Utilities (a bilingual customer assistant, a complaint-triage classifier, a meter-anomaly model and an internal coding agent) they tier systems by risk, report results with clustered, paired and grader-corrected uncertainty, audit a public benchmark before it informs a model choice, write and back-test release criteria, turn incidents into regression cases and brief a mock board. All logs, traces and incidents are synthetic. Single-system gates are AE-303; service objectives are AE-403.

**Who it is for:** Specialists. Engineers who have completed the level 300 core and the practicum, or can show equivalent work: an AI system they built, operated and defended in review.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**Wadi Noor Utilities.** Wadi Noor Utilities is a fictional water and electricity utility with four AI systems: Rafid, a bilingual customer assistant; Fariz, a complaint-triage classifier; Raqeeb, a meter-anomaly model; and Bannaa, an internal coding agent. Participants build its evaluation programme for the release board: an inventory and risk tiers, item-level statistics, an audit of a public benchmark slice, release criteria and their back-test, monitoring that turns incidents into regression cases, and a scorecard and briefing. Every log, trace, incident and model output is synthetic and generated with a fixed seed; the one public item set is 40 questions of MMLU-Redux (CC BY 4.0).

## The course

### Day 1: Evaluation as a system

Slides: https://sdaiaacademy.github.io/ae-405/slides/day1.md

- **Session 1: An inventory comes before a suite**
  - Explain what an evaluation programme decides that a single suite cannot
  - Reconcile inconsistent records into one inventory row per system
  - Identify the evidence a system lacks against a stated baseline
  - [Lab 1.1: An inventory of four systems (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D1_1_inventory.ipynb)
- **Session 2: Tiering by impact, autonomy and reach**
  - Rate a system's likelihood and impact on the national four-level scales
  - Apply a tier rule that adds autonomy and reach to the national risk level
  - Resolve a rating disagreement by the fact that decides it
  - [Lab 1.2: Twelve systems, one matrix (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D1_2_tiering.ipynb)
- **Session 3: The evidence each tier needs**
  - Name the evidence types a release decision draws on, before and after release
  - Write an evidence matrix that keeps four consistency rules
  - Apply the matrix to new systems with the same result as a second reviewer
  - [Lab 1.3: An evidence matrix a second reviewer can apply (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D1_3_evidence_matrix.ipynb)
- **Session 4: A shared harness and dataset registry**
  - Explain why a shared harness needs a dataset registry
  - Version a dataset by its content and report its language mix
  - Detect leakage of golden items into training data and prompts
  - [Lab 1.4: Two golden sets in the registry (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D1_4_dataset_registry.ipynb)

### Day 2: Statistics of evaluations

Slides: https://sdaiaacademy.github.io/ae-405/slides/day2.md

- **Session 1: Items are a sample**
  - Explain an evaluation score as an estimate from a sample of items
  - Compute naive and clustered standard errors by hand and in code
  - Report an interval at the level the items were drawn
  - [Lab 2.1: Naive and clustered errors (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D2_1_clustered_errors.ipynb)
- **Session 2: Repeated trials**
  - Decompose evaluation variance into within-item and between-item parts
  - Report success in every trial and in any trial with intervals
  - Decide between more samples per item and more items
  - [Lab 2.2: Five samples per item (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D2_2_repeated_trials.ipynb)
- **Session 3: Paired comparisons and power**
  - Explain why a paired comparison is more precise than an unpaired one
  - Compute a paired difference with a clustered bootstrap interval
  - Size a follow-up evaluation for a stated minimum effect
  - [Lab 2.3: Paired comparison and the next sample size (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D2_3_paired_power.ipynb)
- **Session 4: Graders are instruments**
  - Explain why an observed pass rate from a grader is biased
  - Correct a pass rate with measured sensitivity and specificity
  - Carry the uncertainty of both data sets into the corrected interval
  - [Lab 2.4: Correcting a grader (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D2_4_grader_correction.ipynb)

### Day 3: Benchmarks and release criteria

Slides: https://sdaiaacademy.github.io/ae-405/slides/day3.md

- **Session 1: Auditing a public benchmark**
  - Judge whether a benchmark measures what a decision needs
  - Estimate a benchmark's label-error rate with an interval
  - Recognise contamination signals in item-level results
  - [Lab 3.1: A forty-item benchmark audit (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D3_1_benchmark_audit.ipynb)
- **Session 2: Harness and budget effects**
  - Explain how template, extraction and token budget change a score
  - Compute rankings per harness configuration and the rank change
  - Re-run one configuration to check that a provided result reproduces
  - [Lab 3.2: Harness and budget effects (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D3_2_harness_budget.ipynb)
- **Session 3: Writing release criteria**
  - Distinguish blocking from advisory release checks
  - Write a non-inferiority check on the lower bound of a paired interval
  - Evaluate a candidate against a criteria file and explain the verdict
  - [Lab 3.3: Release criteria for Fariz (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D3_3_release_criteria.ipynb)
- **Session 4: Back-testing criteria**
  - Back-test release criteria against past release candidates
  - Estimate the noise floor of an evaluation from an A/A comparison
  - Explain a block that the noise floor accounts for
  - [Lab 3.4: Eight candidates, one noise floor (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D3_4_backtest.ipynb)

### Day 4: After release and to the board

Slides: https://sdaiaacademy.github.io/ae-405/slides/day4.md

- **Session 1: Change classes and exceptions**
  - Classify a proposed change by what it changes
  - Set the gates each change class triggers at each tier
  - Grant an exception with an expiry, an owner and a follow-up
  - [Lab 4.1: Six changes, their gates and one exception (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D4_1_change_classes.ipynb)
- **Session 2: Monitoring that feeds the suite**
  - Design per-slice monitoring signals with thresholds and owners
  - Detect a drift in sampled production grades
  - Turn an incident into regression cases with provenance
  - [Lab 4.2: A drift and three regression cases (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D4_2_drift_regression.ipynb)
- **Session 3: Scorecards with uncertainty**
  - Report a release result with intervals by language and customer group
  - State residual risk and the limits of an evaluation in plain words
  - Compute cost per successful task alongside quality
  - [Lab 4.3: A one-page scorecard (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D4_3_scorecard.ipynb)
- **Session 4: Briefing a release board**
  - Structure a five-minute release briefing around a decision
  - Trace every number in a briefing to the scorecard
  - Answer a board challenge with evidence and a condition
  - [Lab 4.4: Five minutes before the board (25 min)](https://sdaiaacademy.github.io/ae-405/labs/D4_4_board_briefing.ipynb)

### Capstone: Capstone project presentations

Slides: https://sdaiaacademy.github.io/ae-405/slides/capstone.md

## Capstone

An evaluation programme (tiering, analysis plan, release criteria with back-test, monitoring plan, scorecard) for Wadi Noor or an anonymised system from the participant's work, in a public repository whose README reports measured results, defended before a panel that presents a new release candidate

**What you submit:** A public GitHub repository whose README reports measured results: the tiering and evidence matrix, the analysis notebook with clustered, paired and grader-corrected intervals and a follow-up sample size, the criteria file with its back-test, the monitoring plan with owners and regression cases, and the one-page scorecard. Run logs and the commit history stay in the repository. Then a live defence: a ten-minute briefing, and ten minutes in which the participant re-runs one analysis and applies the criteria to a release candidate the panel introduces.

**Rubric:**

- Tiering: 20%
- Statistics: 25%
- Release criteria and back-test: 25%
- Monitoring: 15%
- Scorecard: 15%

## Outcomes

- **LO1** Compute clustered, paired and grader-corrected intervals for evaluation results and the number of items needed to detect a stated effect, given item-level logs with five samples per item for two configurations and a grader with measured error rates (Applied) Evidence: a notebook that a reviewer re-runs to the same intervals, including the sample size for a follow-up evaluation
- **LO2** Design a risk-tiered evaluation programme that states the evidence each tier needs before and after release, given an inventory of twelve synthetic systems scored with the national likelihood and impact matrix (Performance) Evidence: a tiering rationale and evidence matrix that a second reviewer applies to two new systems with the same result
- **LO3** Audit a public benchmark for construct validity, label errors, contamination signals and sensitivity to harness and token budget, given a 40-item benchmark slice and two harness configurations (Performance) Evidence: an audit note with an estimated label-error rate, the rank change between configurations and a verdict on fitness for the decision
- **LO4** Specify blocking and advisory release criteria with non-inferiority margins and back-test them against history, given results for eight past release candidates, one of them inside the noise floor (Performance) Evidence: a criteria file and back-test table showing which candidates would have shipped and why
- **LO5** Design post-release monitoring that grades sampled production traffic and turns incidents into regression cases, given synthetic production traces with a seeded drift (Performance) Evidence: a monitoring plan with signals, thresholds and named owners, and regression cases merged into the suite
- **LO6** Defend a release recommendation with its uncertainty, residual risk and cost before a decision board, given a model upgrade with mixed results across languages and customer groups (Performance) Evidence: a one-page scorecard and a five-minute briefing that withstands two challenges from the board

## Tools

- **Evaluation harness with item-level logs:** Inspect, lm-evaluation-harness, promptfoo
- **Language model access through a chat-completions style endpoint:** a locally served open-weight model, a free hosted open-weight model, any commercial API
- **Trace store with online evaluation:** Langfuse, Arize Phoenix, MLflow
- **Statistics and simulation:** SciPy, statsmodels

## Prerequisites

- AE-303 Evaluation-Driven Development for Language Model Applications
- AE-305 Operating Machine Learning and Language Model Systems
- Computes a bootstrap interval and a paired difference in Python
- Has maintained an evaluation suite or release gate for a deployed system

## Sources

### National references

- [National AI Risk Management Framework, full text in Arabic (SDAIA, April 2026)](https://sdaia.gov.sa/ar/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryAr.pdf)
- [National AI Risk Management Framework, English executive summary (SDAIA, April 2026)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf)
- [Principles of AI Ethics (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [Generative AI Guideline for Government (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [Generative AI Guideline for Public (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenerativeAIPublicEN.pdf)
- [Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [Data Classification Policy (National Data Management Office, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)

### Statistics of evaluations

- [Miller, Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (2024)](https://arxiv.org/abs/2411.00640)
- [Rogan and Gladen, Estimating prevalence from the results of a screening test, American Journal of Epidemiology 107(1), 1978](https://doi.org/10.1093/oxfordjournals.aje.a112510)
- [statsmodels: proportion_confint (Wilson and other intervals)](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html)

### Benchmarks and harnesses

- [Gema et al., Are We Done with MMLU? (MMLU-Redux), 2024](https://arxiv.org/abs/2406.04127)
- [MMLU-Redux 2.0 dataset (edinburgh-dawg, CC BY 4.0)](https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0)
- [Biderman et al., Lessons from the Trenches on Reproducible Evaluation of Language Models, 2024](https://arxiv.org/abs/2405.14782)
- [Anthropic, Quantifying infrastructure noise in agentic coding evals (February 2026)](https://www.anthropic.com/engineering/infrastructure-noise)
- [Needham et al., Large Language Models Often Know When They Are Being Evaluated, 2025](https://arxiv.org/abs/2505.23836)

### Tools (examples, not endorsements)

- [Inspect, an open-source framework for language model evaluations (UK AI Security Institute)](https://inspect.aisi.org.uk/)
- [Language Model Evaluation Harness (EleutherAI)](https://github.com/EleutherAI/lm-evaluation-harness)
- [promptfoo is joining OpenAI (March 2026)](https://www.promptfoo.dev/blog/promptfoo-joining-openai)
- [Langfuse documentation](https://langfuse.com/docs)
- [ClickHouse welcomes Langfuse (January 2026)](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability)
- [Arize Phoenix documentation](https://arize.com/docs/phoenix)
- [MLflow documentation](https://mlflow.org/docs/latest/)
- [SciPy documentation](https://docs.scipy.org/doc/scipy/)
- [statsmodels documentation](https://www.statsmodels.org/stable/index.html)
- [OpenRouter: API rate limits for free models](https://openrouter.ai/docs/api/reference/limits)

---

SDAIA Academy · AI Engineering Track · Evaluation Programmes and Release Decisions

Course version 2027.1.0 · engine 1.0.0 · built 2026-12-09 · commit 5c9f92d
