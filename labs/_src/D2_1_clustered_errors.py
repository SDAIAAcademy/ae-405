# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.1 · Naive and clustered errors
#
# Day 2 · Session 1 (Items are a sample) · 25 min.
#
# Rafid's capability suite has 420 questions written from 60 source documents of the tariff book and the service
# guide. Questions from one document tend to pass or fail together. You compute the interval a dashboard would show
# and the one the sample actually supports, by hand on five items first, then on all 420.
#
# **Reference state.** `data/logs/rafid_items.csv`: item-level results, five samples per item, configurations A and
# B (this lab uses A). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Item means from five samples (4')
# - [ ] 2 · By hand: five items in two documents (5')
# - [ ] 3 · Naive standard error and interval (4')
# - [ ] 4 · Clustered standard error and design effect (7')
# - [ ] 5 · By language, and the sentence for the report (5')
# - [ ] ✱ Stretch · Clustered bootstrap against the formula
#
# AI policy: **AI-off** for step 2 (as in the supervised check). AI-tutor for the rest: hints, not the analysis.

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-405.git"
    if not Path("/content/ae-405").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-405"], check=True)
    os.chdir("/content/ae-405/labs")
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import wadi as W

logs = pd.read_csv(W.DATA / "logs" / "rafid_items.csv")
A = logs[logs.config == "A"]
print(A.head(), f"\n{A.item_id.nunique()} items, {A.doc.nunique()} documents, {len(A)} rows")

# %% [markdown]
# ## 1 · Item means (4')
#
# The unit of the sample is the item, not the sample: five samples of one question are not five questions.
#
# ✏️ **Exercise** · `item_means(df)` returns one row per item with `doc`, `language`, `group` and `score`, the mean of
# `passed` over the five samples.

# %%
def item_means(df: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    return (df.groupby(["item_id", "doc", "language", "group"], as_index=False)["passed"].mean()
            .rename(columns={"passed": "score"}))
    # END SOLUTION


# %%
try:
    items = item_means(A)
except NotImplementedError:
    items = (A.groupby(["item_id", "doc", "language", "group"], as_index=False)["passed"].mean()
             .rename(columns={"passed": "score"}))
    print("(safety net: item means computed for you)")
W.check(len(items) == 420, "420 items")
print(f"mean score: {items.score.mean():.4f}")

# %% [markdown]
# ## 2 · By hand: five items in two documents (5')
#
# **AI-off.** Five item scores: D1 has 1.0, 0.8, 1.0; D2 has 0.2, 0.4. Compute with a calculator:
#
# 1. the mean;
# 2. the naive standard error, `sd / sqrt(n)` with the sample standard deviation (divide by n - 1);
# 3. the clustered standard error: subtract the mean from each score, add the residuals **within each document**,
#    square each document's sum, add the squares, take the square root and divide by n.
#
# Return your three numbers from `hand()`, rounded to 4 places.

# %%
def hand() -> dict:
    # BEGIN SOLUTION
    return {"mean": 0.68, "naive_se": 0.1625, "clustered_se": 0.2150}
    # END SOLUTION


# %%
toy = np.array([1.0, 0.8, 1.0, 0.2, 0.4])
toy_doc = np.array(["D1", "D1", "D1", "D2", "D2"])
try:
    HAND = hand()
except NotImplementedError:
    HAND = None
if HAND:
    W.check(abs(HAND["mean"] - 0.68) < 1e-3, "the mean")
    W.check(abs(HAND["naive_se"] - 0.1625) < 2e-3, "the naive standard error")
    W.check(abs(HAND["clustered_se"] - 0.2150) < 2e-3, "the clustered standard error")
else:
    print("Answers: mean 0.68, naive 0.1625, clustered 0.2150. Residual sums: D1 +0.76, D2 -0.76.")

# %% [markdown]
# ## 3 · The naive interval (4')
#
# ✏️ **Exercise** · `naive_se(values)`: the sample standard deviation over the square root of n.

# %%
def naive_se(values) -> float:
    # BEGIN SOLUTION
    v = np.asarray(values, dtype=float)
    return float(v.std(ddof=1) / np.sqrt(len(v)))
    # END SOLUTION


# %%
try:
    se_n = naive_se(items.score)
    W.check(abs(naive_se(toy) - 0.1625) < 1e-3, "naive_se matches the hand calculation")
except NotImplementedError:
    se_n = W.reference("clustered_errors")["naive_se"]
m = items.score.mean()
print(f"naive: {m:.3f} ± {1.96 * se_n:.3f}  ->  ({m - 1.96 * se_n:.3f}, {m + 1.96 * se_n:.3f})")

# %% [markdown]
# ## 4 · Clustered standard error (7')
#
# ✏️ **Exercise** · `clustered_se(values, clusters)`: residuals from the overall mean, summed within each cluster,
# squared, summed over clusters; the square root of that, divided by n. Then the design effect is
# `(clustered / naive) ** 2`: how many times more items the clustered sample needs for the same precision.

# %%
def clustered_se(values, clusters) -> float:
    # BEGIN SOLUTION
    v = np.asarray(values, dtype=float)
    r = pd.Series(v - v.mean()).groupby(np.asarray(clusters)).sum()
    return float(np.sqrt((r ** 2).sum()) / len(v))
    # END SOLUTION


# %%
try:
    se_c = clustered_se(items.score, items.doc)
    W.check(abs(clustered_se(toy, toy_doc) - 0.2150) < 1e-3, "clustered_se matches the hand calculation")
except NotImplementedError:
    se_c = W.reference("clustered_errors")["clustered_se"]
deff = (se_c / se_n) ** 2
print(f"naive SE {se_n:.4f}   clustered SE {se_c:.4f}   ratio {se_c / se_n:.2f}   design effect {deff:.1f}")
print(f"clustered: ({m - 1.96 * se_c:.3f}, {m + 1.96 * se_c:.3f})")
print(f"effective sample size: {len(items) / deff:.0f} independent items, not 420")
W.check(se_c > 1.5 * se_n, "the clustered error is far larger than the naive one")

# %% [markdown]
# **Look at** the effective sample size. The suite has 420 questions but behaves like fewer than 100 independent
# ones, because 60 documents drive most of the variation.
#
# ## 5 · By language, and the sentence for the report (5')
#
# ✏️ **Exercise** · `by_language(items)` returns a table with one row per language: `n`, `mean`, `naive_se`,
# `clustered_se`, and the clustered 95% interval `lo`, `hi`.

# %%
def by_language(df: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for lang, g in df.groupby("language"):
        se = clustered_se(g.score, g.doc)
        rows.append({"language": lang, "n": len(g), "mean": g.score.mean(), "naive_se": naive_se(g.score),
                     "clustered_se": se, "lo": g.score.mean() - 1.96 * se, "hi": g.score.mean() + 1.96 * se})
    return pd.DataFrame(rows).set_index("language")
    # END SOLUTION


# %%
try:
    lang = by_language(items)
except NotImplementedError:
    ref = W.reference("clustered_errors")["by_language"]
    lang = pd.DataFrame(ref).T
    lang["lo"] = lang["mean"] - 1.96 * lang["clustered_se"]
    lang["hi"] = lang["mean"] + 1.96 * lang["clustered_se"]
print(lang.round(4).to_string())
W.check(lang.loc["ar", "mean"] < lang.loc["en", "mean"], "Arabic items pass less often")
sentence = (f"Rafid (configuration A) passes {m:.1%} of 420 items (95% interval {m - 1.96 * se_c:.1%} to "
            f"{m + 1.96 * se_c:.1%}, clustered by 60 source documents); Arabic {lang.loc['ar', 'mean']:.1%}, "
            f"English {lang.loc['en', 'mean']:.1%}.")
print(sentence)
W.write_json(W.artifacts("lab-2-1") / "result.json", {"mean": m, "naive_se": se_n, "clustered_se": se_c,
                                                       "sentence": sentence})

# %% [markdown]
# ## ✱ Stretch · Clustered bootstrap against the formula
#
# Resample whole documents with replacement and recompute the mean, many times. Does the spread of the draws
# match the clustered formula?

# %%
draws = W.cluster_boot_mean(items.score, items.doc, n_boot=W.pick(4000, 800))
print(f"bootstrap SE {draws.std(ddof=1):.4f} against clustered formula {se_c:.4f}")

# %% [markdown]
# ## Check yourself
#
# 1. Why are the five samples of one item averaged before the standard error, rather than treated as 2,100 results?
# 2. The clustered interval is about twice as wide. Has the evaluation become worse?
# 3. Where would clustering come from in a suite you know: documents, conversations, templates, authors?
#
# <details><summary>Answers</summary>
#
# 1. The question is sampled from a population of questions; the samples are repeated measurements of one question.
#    Treating them as independent questions pretends the suite is five times larger than it is.
# 2. No: it has become honest. The naive interval claimed a precision the sample never had.
# 3. Any shared source: questions written from one document, turns of one conversation, variants of one template,
#    items one annotator wrote. Cluster at the level the items were drawn.
#
# </details>
#
# **Carry forward.** The capstone's analysis notebook reports every interval this way, with its clustering stated.
