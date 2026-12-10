# Evaluation Programmes and Release Decisions: labs

## Quick start

**Google Colab.** Open a notebook from the [course page](https://sdaiaacademy.github.io/ae-405/), or directly:
`https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/<notebook>.ipynb`. The first cell
clones this repository; Colab already has the libraries the labs use (`requirements-colab.txt` lists them).

**Locally.**

```bash
git clone https://github.com/SDAIAAcademy/ae-405
cd ae-405/labs
cp .env.example .env            # only needed for the two labs that can call a model
uv sync                         # creates the environment from pyproject.toml (uv.lock pins every version)
uv run jupyter lab
```

Run `00_setup_check.ipynb` once before Day 1. On Windows, run `git config --global core.longpaths true` before cloning
if your user folder has a long path.

Everything runs on a laptop processor in a few seconds per cell. Nothing is downloaded but this repository.

## Which labs call a model

Fourteen of the sixteen labs are plain analysis on supplied files and never call a model. Two can:

| Lab | What is sent | Calls | Without a key |
|---|---|---|---|
| 3.2 · Harness and budget effects | the 40 benchmark items, to re-run one cell | 40 | the scripted stand-in replays the provided replies with seeded variation |
| 4.2 · A drift and three regression cases (stretch only) | ten traces, to re-grade them | 10 | the scripted stand-in grades with the grader's measured error rates |

Each prints which one answered. To use a free hosted model, put these in `.env`:

| Setting | Default | Notes |
|---|---|---|
| `WN_PROVIDER` | empty (the stand-in) | `openrouter` to call a hosted model |
| `OPENROUTER_API_KEY` | | a free key from <https://openrouter.ai/keys> |
| `WN_MODEL` | `google/gemma-4-31b-it:free` | any free model (IDs ending in `:free`); free models change often |
| `WN_QUICK` | `0` | `1` uses fewer bootstrap draws, for a quick run |

Free models allow a limited number of requests a day; both labs together need 50.

## Notebooks

| Unit | Session | Notebook |
|---|---|---|
| Setup | Check the environment | [`00_setup_check.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/00_setup_check.ipynb) |
| Day 1 | Session 1 · An inventory comes before a suite | [`D1_1_inventory.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D1_1_inventory.ipynb) |
| Day 1 | Session 2 · Tiering by impact, autonomy and reach | [`D1_2_tiering.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D1_2_tiering.ipynb) |
| Day 1 | Session 3 · The evidence each tier needs | [`D1_3_evidence_matrix.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D1_3_evidence_matrix.ipynb) |
| Day 1 | Session 4 · A shared harness and dataset registry | [`D1_4_dataset_registry.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D1_4_dataset_registry.ipynb) |
| Day 2 | Session 1 · Items are a sample | [`D2_1_clustered_errors.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D2_1_clustered_errors.ipynb) |
| Day 2 | Session 2 · Repeated trials | [`D2_2_repeated_trials.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D2_2_repeated_trials.ipynb) |
| Day 2 | Session 3 · Paired comparisons and power | [`D2_3_paired_power.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D2_3_paired_power.ipynb) |
| Day 2 | Session 4 · Graders are instruments | [`D2_4_grader_correction.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D2_4_grader_correction.ipynb) |
| Day 3 | Session 1 · Auditing a public benchmark | [`D3_1_benchmark_audit.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D3_1_benchmark_audit.ipynb) |
| Day 3 | Session 2 · Harness and budget effects | [`D3_2_harness_budget.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D3_2_harness_budget.ipynb) |
| Day 3 | Session 3 · Writing release criteria | [`D3_3_release_criteria.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D3_3_release_criteria.ipynb) |
| Day 3 | Session 4 · Back-testing criteria | [`D3_4_backtest.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D3_4_backtest.ipynb) |
| Day 4 | Session 1 · Change classes and exceptions | [`D4_1_change_classes.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D4_1_change_classes.ipynb) |
| Day 4 | Session 2 · Monitoring that feeds the suite | [`D4_2_drift_regression.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D4_2_drift_regression.ipynb) |
| Day 4 | Session 3 · Scorecards with uncertainty | [`D4_3_scorecard.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D4_3_scorecard.ipynb) |
| Day 4 | Session 4 · Briefing a release board | [`D4_4_board_briefing.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-405/blob/main/labs/D4_4_board_briefing.ipynb) |

Exercises are marked **✏️ Exercise** and raise `NotImplementedError` until you fill them in; the cell after each one
falls back to a supplied reference, so the rest of the lab still runs. Complete reference versions are in
`solutions/`, and `solutions/answer_key.md` lists the results each lab should reach. Cells marked **✱ Stretch** are
optional. Self-checks print ✅, or stop with ❌ and the reason.

Labs do not depend on each other: each starts from files in `data/`. What a lab writes goes to `artifacts/<lab>/`,
which git ignores. Delete `artifacts/` before running the course's `academy check`.

The notebooks are generated from the percent-format sources in `_src/` by `_tools/py2nb.py`
(`uv run python _tools/py2nb.py` from `labs/`), which also writes the solutions. Edit the sources, not the notebooks.

## The case study: Wadi Noor Utilities

Synthetic and deterministic, dated around **1 November 2026**; no personal data. `prepare_data.py` (standard
library, seed 405) writes everything in `data/` and checks the planted problems with `--check`.

| Data | Folder | Contents | Labs |
|---|---|---|---|
| Inventory exports | `inventory/` | the IT asset list, a team survey and the procurement register, which disagree; the change log and the evidence register | 1.1 |
| Twelve systems | `tiering/` | twelve systems with their factors, a neighbour's scores, two new systems and a second reviewer | 1.2, 1.3 |
| Registry | `registry/` | Fariz's training and golden sets, Rafid's golden set and system prompt | 1.4 |
| Rafid's logs | `logs/` | 420 items from 60 documents, five samples each, configurations A and B; a grader calibration set | 2.1 to 2.4 |
| Benchmark slice | `benchmark/` | 40 MMLU-Redux 2.0 virology items (CC BY 4.0) with their re-annotation; **synthetic** replies of three fictional models | 3.1, 3.2 |
| Fariz v4 and v5 | `fariz/` | predictions on 377 golden complaints, operations figures | 3.3 |
| Back-test | `backtest/` | criteria, eight past candidates of Rafid with item-level results, an A/A run | 3.4 |
| Changes | `changes/` | six proposals, the adopted evidence matrix, the change-class policy | 4.1 |
| Monitoring | `monitoring/`, `suite/` | eight weeks of graded traces, INC-2611, the regression suite v7 | 4.2 |
| Release | `release/` | Rafid 3.2's item-level results, criteria v2, the board's scorecard and challenges | 4.3, 4.4 |
| Capstone | `capstone_panel/` | a rehearsal release candidate in the same format | capstone |
| References | `reference/` | the expected results that the safety-net cells read | all |

`wadi.py` holds the shared helpers: reading the data, the Wilson interval, the clustered and paired bootstraps
(resampling documents), Arabic normalisation, and the model call with its stand-ins.

The benchmark slice is rebuilt from the public dataset by `_tools/fetch_benchmark.py`; the committed files are what
the labs use.

## Capstone

`capstone/README.md` is the brief, `capstone/TEMPLATE_README.md` the README to fill, and `capstone/starter.py` a
starting analysis: paired intervals by slice and a verdict under a criteria file.
