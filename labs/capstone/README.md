# Capstone · An evaluation programme, defended

The capstone is individual. You design the **evaluation programme** for one AI system: Wadi Noor's (any of Rafid,
Fariz, Raqeeb or Bannaa, with the course's synthetic data) or an anonymised system from your work. You publish it in a
**public repository** whose README reports measured results. Then you defend it before a panel: a **ten-minute
briefing**, and **ten minutes** in which you re-run one analysis and apply your criteria to a release candidate the
panel brings.

Use the course's synthetic data, or data you generate yourself. No personal data and no internal documents from your
entity. If you use a system from work, describe it in general terms and replace every number you cannot publish with
synthetic data of the same shape.

## Minimum requirements

1. **Tiering.** The system on the national likelihood and impact scales, with the reasons for each level, its tier
   under the office's rule (autonomy and reach included), and the evidence matrix for that tier, including which gates
   each class of change triggers.
2. **Statistics.** An analysis notebook on item-level results with at least two configurations and repeated samples:
   - a clustered interval and the design effect;
   - a paired comparison with its interval;
   - a grader-corrected pass rate, if a grader is used, with its interval;
   - the sample size needed to detect an effect you state and justify.
3. **Release criteria and back-test.** A dated criteria file (blocking and advisory checks, non-inferiority margins, a
   floor where safety is at stake), back-tested on at least five past or simulated candidates, with the A/A noise
   floor and every false block or false pass explained.
4. **Monitoring.** A plan with signals per slice, thresholds, sample sizes, owners and actions, an alert rule shown
   firing (or not) on traces, and at least three regression cases written from an incident, with provenance.
5. **Scorecard.** One page: the decision under your criteria, results with intervals overall and by slice, cost per
   successful task, residual risk in plain words, conditions, and the limits of the evaluation.
6. **Reproducibility.** It runs from a clean clone with `uv run`. Every number in the README is backed by a committed
   file, and the run logs and commit history stay in the repository.

## Rubric

| Criterion | Points |
|---|---|
| Tiering | 20 |
| Statistics | 25 |
| Release criteria and back-test | 25 |
| Monitoring | 15 |
| Scorecard | 15 |

The capstone repository counts for 60% of the course result, and you need at least 60% on this rubric. The live panel
defence counts for 20%. The supervised check counts for the other 20%: a hand calculation of intervals and a sample
size, and a benchmark-audit scenario, without AI assistance. The pass mark is 70% overall.

**AI policy.** AI-full: assistants and coding agents are allowed. Keep the transcripts and run logs with timestamps;
they are part of the evidence of authorship, together with the defence.

## The defence

- **Ten minutes:** brief your programme as you briefed Rafid 3.2: the decision your criteria give on your own
  scorecard, the evidence, the uncertainty, the residual risk, the cost and the conditions.
- **Ten minutes:** the panel hands you item-level results for a new release candidate, in the format of
  `data/release/rafid_3_2_items.csv`. You run your analysis on it, apply your criteria and give a verdict with its
  reasons. Your notebook should run on a new file without edits.

`data/capstone_panel/candidate_items.csv` is a rehearsal candidate in that format. The panel may bring a different
one.

## Getting started

```bash
cd labs
uv sync
uv run python capstone/starter.py data/capstone_panel/candidate_items.csv --criteria data/release/criteria_rafid_v2.json
```

`starter.py` computes paired intervals by language and customer group, resampling documents, and applies a criteria
file of the course's shape. Copy it into your repository, then replace and extend it. Copy `TEMPLATE_README.md` as
your repository's README and fill every section with measured results.
