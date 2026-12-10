<!-- academy:title -->
# Evaluation Programmes and Release Decisions

برامج التقييم وقرارات الإطلاق

AI Engineering Track · SDAIA Academy · AE-405 · Level 400

Decide when an AI system is good enough to release, with evidence tiered by risk and uncertainty a board can act on

Participants design how an organisation decides that an AI system is good enough to release, and how it keeps knowing afterwards. For the fictional Wadi Noor Utilities (a bilingual customer assistant, a complaint-triage classifier, a meter-anomaly model and an internal coding agent) they tier systems by risk, report results with clustered, paired and grader-corrected uncertainty, audit a public benchmark before it informs a model choice, write and back-test release criteria, turn incidents into regression cases and brief a mock board. All logs, traces and incidents are synthetic. Single-system gates are AE-303; service objectives are AE-403.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ae-405/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Compute clustered, paired and grader-corrected intervals for evaluation results and the number of items needed to detect a stated effect, given item-level logs with five samples per item for two configurations and a grader with measured error rates | Applied | a notebook that a reviewer re-runs to the same intervals, including the sample size for a follow-up evaluation |
| LO2 | Design a risk-tiered evaluation programme that states the evidence each tier needs before and after release, given an inventory of twelve synthetic systems scored with the national likelihood and impact matrix | Performance | a tiering rationale and evidence matrix that a second reviewer applies to two new systems with the same result |
| LO3 | Audit a public benchmark for construct validity, label errors, contamination signals and sensitivity to harness and token budget, given a 40-item benchmark slice and two harness configurations | Performance | an audit note with an estimated label-error rate, the rank change between configurations and a verdict on fitness for the decision |
| LO4 | Specify blocking and advisory release criteria with non-inferiority margins and back-test them against history, given results for eight past release candidates, one of them inside the noise floor | Performance | a criteria file and back-test table showing which candidates would have shipped and why |
| LO5 | Design post-release monitoring that grades sampled production traffic and turns incidents into regression cases, given synthetic production traces with a seeded drift | Performance | a monitoring plan with signals, thresholds and named owners, and regression cases merged into the suite |
| LO6 | Defend a release recommendation with its uncertainty, residual risk and cost before a decision board, given a model upgrade with mixed results across languages and customer groups | Performance | a one-page scorecard and a five-minute briefing that withstands two challenges from the board |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Evaluation as a system | An inventory comes before a suite; Tiering by impact, autonomy and reach; The evidence each tier needs; A shared harness and dataset registry | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Statistics of evaluations | Items are a sample; Repeated trials; Paired comparisons and power; Graders are instruments | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Benchmarks and release criteria | Auditing a public benchmark; Harness and budget effects; Writing release criteria; Back-testing criteria | [`slides/day3.html`](slides/day3.html) |
| Day 4 | After release and to the board | Change classes and exceptions; Monitoring that feeds the suite; Scorecards with uncertainty; Briefing a release board | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone project presentations |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Wadi Noor Utilities** (fictional) supplies water and electricity and runs four AI systems: **Rafid**, a bilingual customer assistant; **Fariz**, a complaint-triage classifier that sends leak and safety reports to the emergency desk; **Raqeeb**, a meter-anomaly model whose flags hold bills; and **Bannaa**, an internal coding agent. Its new evaluation office must tell the release board, chaired by the chief risk officer, when each is good enough to release and how it keeps knowing afterwards.

Every log, trace, incident and model output in `labs/data/` is synthetic, written by `labs/prepare_data.py` with a fixed seed, and holds no personal data. The one public item set is a 40-question slice of MMLU-Redux 2.0 (virology), used under CC BY 4.0 with its re-annotation.

## How the course is organised

Four teaching days of four sessions, each about 25 minutes of ideas and a 25-minute notebook lab, then a capstone day. Every lab starts from supplied files, so none depends on another; each has a solution in `labs/solutions/`. Every session ends with a checkpoint, and `assessments/bank.json` holds practice questions by outcome.

| Day | What participants decide |
|---|---|
| 1 | Which systems exist, how risky each is on the national likelihood and impact scales, which evidence each tier needs, and how every golden set is registered |
| 2 | How uncertain a result is: clustered, repeated, paired and grader-corrected intervals, and the size of the next evaluation (hand calculations without AI assistance) |
| 3 | Whether a public benchmark can inform a model choice, and which release criteria would have made the right calls on past candidates |
| 4 | Which gates a change triggers, what production monitoring watches, and how to brief the board on one release |

Guided pre-work, before Day 1: run `labs/00_setup_check.ipynb`, refresh a bootstrap interval and a paired difference in Python (the prerequisites), and read the English executive summary of the National AI Risk Management Framework. Tracked follow-up task, within four weeks of the capstone: apply one part of the programme (a tier and evidence matrix, an analysis with intervals, or release criteria with a back-test) to a system you run, and report it to the Academy as agreed at enrolment.

AI policy: AI-off for the supervised check and the Day 2 hand calculations; AI-tutor in the other labs (hints, not analyses or criteria); AI-full in the capstone, which is defended live.

Labs use free hosted models only, and only two of them call one (3.2 and 4.2). Without a key they run on a scripted stand-in and say so. Everything runs on a laptop processor or in Google Colab; see `labs/README.md`.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | An inventory of four systems | [`D1_1_inventory.ipynb`](labs/D1_1_inventory.ipynb) |
| 1.2 | Day 1 · Session 2 | Twelve systems, one matrix | [`D1_2_tiering.ipynb`](labs/D1_2_tiering.ipynb) |
| 1.3 | Day 1 · Session 3 | An evidence matrix a second reviewer can apply | [`D1_3_evidence_matrix.ipynb`](labs/D1_3_evidence_matrix.ipynb) |
| 1.4 | Day 1 · Session 4 | Two golden sets in the registry | [`D1_4_dataset_registry.ipynb`](labs/D1_4_dataset_registry.ipynb) |
| 2.1 | Day 2 · Session 1 | Naive and clustered errors | [`D2_1_clustered_errors.ipynb`](labs/D2_1_clustered_errors.ipynb) |
| 2.2 | Day 2 · Session 2 | Five samples per item | [`D2_2_repeated_trials.ipynb`](labs/D2_2_repeated_trials.ipynb) |
| 2.3 | Day 2 · Session 3 | Paired comparison and the next sample size | [`D2_3_paired_power.ipynb`](labs/D2_3_paired_power.ipynb) |
| 2.4 | Day 2 · Session 4 | Correcting a grader | [`D2_4_grader_correction.ipynb`](labs/D2_4_grader_correction.ipynb) |
| 3.1 | Day 3 · Session 1 | A forty-item benchmark audit | [`D3_1_benchmark_audit.ipynb`](labs/D3_1_benchmark_audit.ipynb) |
| 3.2 | Day 3 · Session 2 | Harness and budget effects | [`D3_2_harness_budget.ipynb`](labs/D3_2_harness_budget.ipynb) |
| 3.3 | Day 3 · Session 3 | Release criteria for Fariz | [`D3_3_release_criteria.ipynb`](labs/D3_3_release_criteria.ipynb) |
| 3.4 | Day 3 · Session 4 | Eight candidates, one noise floor | [`D3_4_backtest.ipynb`](labs/D3_4_backtest.ipynb) |
| 4.1 | Day 4 · Session 1 | Six changes, their gates and one exception | [`D4_1_change_classes.ipynb`](labs/D4_1_change_classes.ipynb) |
| 4.2 | Day 4 · Session 2 | A drift and three regression cases | [`D4_2_drift_regression.ipynb`](labs/D4_2_drift_regression.ipynb) |
| 4.3 | Day 4 · Session 3 | A one-page scorecard | [`D4_3_scorecard.ipynb`](labs/D4_3_scorecard.ipynb) |
| 4.4 | Day 4 · Session 4 | Five minutes before the board | [`D4_4_board_briefing.ipynb`](labs/D4_4_board_briefing.ipynb) |
<!-- /academy:labs -->

## Capstone

An evaluation programme (tiering, analysis plan, release criteria with back-test, monitoring plan, scorecard) for Wadi Noor or an anonymised system from the participant's work, in a public repository whose README reports measured results, defended before a panel that presents a new release candidate

**Submission:** a public GitHub repository whose README reports measured results: the tiering and evidence matrix, the analysis notebook with clustered, paired and grader-corrected intervals and a follow-up sample size, the criteria file with its back-test, the monitoring plan with owners and regression cases, and the one-page scorecard, with run logs and commit history kept. Then a live defence: a ten-minute briefing and ten minutes in which the participant re-runs one analysis and applies the criteria to a release candidate the panel introduces.

| Rubric | Weight |
|---|---|
| Tiering | 20 |
| Statistics | 25 |
| Release criteria and back-test | 25 |
| Monitoring | 15 |
| Scorecard | 15 |

Assessment: a supervised check without AI assistance (hand calculation of intervals and sample size, and a benchmark-audit scenario) 20%; the capstone repository 60%; the live panel defence 20%. Passing is 70% overall and at least 60% on the capstone rubric.

## Prerequisites

- AE-303 Evaluation-Driven Development for Language Model Applications
- AE-305 Operating Machine Learning and Language Model Systems
- Computes a bootstrap interval and a paired difference in Python
- Has maintained an evaluation suite or release gate for a deployed system

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Evaluation harness with item-level logs:** Inspect, lm-evaluation-harness, promptfoo
- **Language model access through a chat-completions style endpoint:** a locally served open-weight model, a free hosted open-weight model, any commercial API
- **Trace store with online evaluation:** Langfuse, Arize Phoenix, MLflow
- **Statistics and simulation:** SciPy, statsmodels
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->

### National references

- National AI Risk Management Framework (SDAIA, April 2026): full text in Arabic, https://sdaia.gov.sa/ar/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryAr.pdf ; English executive summary, https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf
- SDAIA AI Ethics Principles: https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf
- SDAIA Generative AI Guidelines: for government, https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf ; for the public, https://sdaia.gov.sa/en/SDAIA/about/Files/GenerativeAIPublicEN.pdf
- Personal Data Protection Law and its implementing regulations: https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf and https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf
- NDMO Data Classification Policy: https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf
