# <System name>: evaluation programme

> One sentence: what the system does, for whom, and the release decision this programme supports.

[Evaluation Programmes and Release Decisions - SDAIA Academy](https://sdaiaacademy.github.io/ae-405/)

**Author:** <name>
**System:** <Wadi Noor's Rafid, Fariz, Raqeeb or Bannaa / an anonymised system from your work>
**Data:** <the course's synthetic data / synthetic data you generated, and how>

## How to run

```bash
uv sync
uv run python analysis.py results/items.csv --criteria criteria.json
```

## 1 · Tiering

| Factor | Level (1 to 4) | Reason |
|---|---|---|
| Likelihood | | |
| Impact | | |
| Autonomy and reach | | |

**Risk level:** <L x I> (<band>). **Tier:** <1, 2 or 3>, because <the rule as applied>.

### Evidence matrix for this tier

| Evidence | Before release | After release | Minimum size |
|---|---|---|---|
| Capability | | | |
| Regression | | | |
| Adversarial | | | |
| Subgroup slices | | | |
| Human review | | | |
| Monitoring | | | |

### Gates by class of change

| Class | Gates at this tier | Own checks | Signers |
|---|---|---|---|
| Prompt | | | |
| Model | | | |
| Retrieval | | | |
| Tool | | | |
| Provider | | | |

## 2 · Statistics

**Results file:** <path>, <N> items from <D> source documents, <k> samples per item, configurations <A> and <B>.

| Quantity | Value | 95% interval | How |
|---|---|---|---|
| Pass rate, naive standard error | | | |
| Pass rate, clustered standard error, design effect | | | |
| Paired difference B - A | | | |
| Grader-corrected pass rate | | | |
| Items needed to detect <effect> | | | |

<Two or three sentences on what changes when the clustering, the pairing and the grader are taken into account.>

## 3 · Release criteria and back-test

**Criteria file:** `criteria.json`, fixed on <date>, before <which results>.

| Id | Blocking or advisory | Check | Rule | Why this margin or floor |
|---|---|---|---|---|
| | | | | |

**Noise floor:** A/A half-width <x> points against a margin of <y>.

| Candidate | What changed | What happened | Criteria say | Call |
|---|---|---|---|---|
| | | | | right / false pass / false block / unknown |

<What the back-test shows, and the one change you would make to the criteria.>

## 4 · Monitoring

| Signal | Slice | Sample per week | Threshold | Owner | Action |
|---|---|---|---|---|---|
| | | | | | |

**Alert rule shown on traces:** <file, week it fires or why it does not>.

**Regression cases from an incident:** <file>; each case names its provenance.

## 5 · Scorecard

<The one page, or a link to `scorecard.md`.>

## Limits

<What this programme does not measure, and what the intervals cannot tell the board.>

## AI use

<Which assistants or agents you used, for what; the transcripts are in `logs/`.>
