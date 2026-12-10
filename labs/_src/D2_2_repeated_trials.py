# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.2 · Five samples per item
#
# Day 2 · Session 2 (Repeated trials) · 25 min.
#
# Every Rafid item was answered five times. Some items pass every time, some never, some flip. You split the
# variance into the part that comes from which item was asked and the part that comes from asking it again, report
# success in every trial and in any trial with intervals, and decide what to buy next: more samples or more items.
#
# **Reference state.** `data/logs/rafid_items.csv`, configuration A. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Within-item and between-item variance (7')
# - [ ] 2 · Success in every trial and in any trial (6')
# - [ ] 3 · Intervals for both, resampling documents (5')
# - [ ] 4 · More samples or more items (5')
# - [ ] 5 · The sentence for the report (2')
# - [ ] ✱ Stretch · Which items are flaky?
#
# AI policy: AI-tutor.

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

A = pd.read_csv(W.DATA / "logs" / "rafid_items.csv").query("config == 'A'")
wide = A.pivot_table(index=["item_id", "doc", "language"], columns="sample", values="passed").reset_index()
S = wide[[1, 2, 3, 4, 5]].to_numpy()
print(wide.head(), S.shape)

# %% [markdown]
# ## 1 · Two sources of variance (7')
#
# For a pass or fail result, the total variance of one sample splits into:
#
# - **within** an item: the mean over items of each item's sample variance (five samples, divide by 4);
# - **between** items: the variance of the item means minus `within / k`, where k = 5 is the samples per item.
#
# ✏️ **Exercise** · `decompose(S)` returns `{"within": ..., "between": ..., "total": ...}`, where `total` is the
# variance of all the samples pooled (divide by N - 1).

# %%
def decompose(S: np.ndarray) -> dict:
    # BEGIN SOLUTION
    k = S.shape[1]
    within = float(S.var(axis=1, ddof=1).mean())
    between = float(S.mean(axis=1).var(ddof=1) - within / k)
    return {"within": within, "between": between, "total": float(S.ravel().var(ddof=1))}
    # END SOLUTION


# %%
try:
    V = decompose(S)
except NotImplementedError:
    V = W.reference("repeated_trials")
print({k: round(v, 4) for k, v in V.items() if k in ("within", "between", "total")})
W.check(abs(V["within"] + V["between"] - V["total"]) < 0.01, "within plus between is about the total")
print(f"share from asking again: {V['within'] / (V['within'] + V['between']):.0%}")

# %% [markdown]
# **Look at** the share. Most of the variation of a single answer comes from asking again, not from which question
# was asked. That is what repeated sampling can reduce, and what a single run hides.
#
# ## 2 · Every trial and any trial (6')
#
# For an assistant a customer meets once, "passes on any of five tries" is a capability claim and "passes on all five"
# is a reliability claim (pass^5 and pass@5 in AE-303).
#
# ✏️ **Exercise** · `every_any(S)` returns two arrays of 0 and 1, one value per item: passed in every trial, passed
# in any trial.

# %%
def every_any(S: np.ndarray):
    # BEGIN SOLUTION
    return S.min(axis=1), S.max(axis=1)
    # END SOLUTION


# %%
try:
    every, any_ = every_any(S)
except NotImplementedError:
    every, any_ = S.min(axis=1), S.max(axis=1)
    print("(safety net: computed for you)")
print(f"mean of one sample {S.mean():.3f}   every trial {every.mean():.3f}   any trial {any_.mean():.3f}")
W.check(every.mean() < S.mean() < any_.mean(), "every < mean < any")

# %% [markdown]
# ## 3 · Intervals, resampling documents (5')
#
# Use `W.cluster_boot_mean(values, clusters)`: it resamples whole documents and returns the bootstrap draws of the
# mean. Report a 95% percentile interval for each of the three numbers.

# %%
def interval(values, clusters):
    # BEGIN SOLUTION
    d = W.cluster_boot_mean(values, clusters)
    return float(np.quantile(d, 0.025)), float(np.quantile(d, 0.975))
    # END SOLUTION


# %%
try:
    table = pd.DataFrame({name: [v.mean(), *interval(v, wide.doc)] for name, v in
                          {"one sample": S.mean(axis=1), "every trial": every, "any trial": any_}.items()},
                         index=["estimate", "lo", "hi"]).T
except NotImplementedError:
    ref = W.reference("repeated_trials")
    table = pd.DataFrame({"estimate": [ref["mean"], ref["pass_all_5"], ref["pass_any_5"]]},
                         index=["one sample", "every trial", "any trial"])
print(table.round(3).to_string())

# %% [markdown]
# ## 4 · More samples or more items (5')
#
# Ignoring clustering for a moment, the variance of the suite's mean with n items and k samples each is
# `(between + within / k) / n`. A fifth sample of every item costs as much as a quarter more items.
#
# ✏️ **Exercise** · `se_plan(n, k)` returns that standard error. Fill the table and decide.

# %%
def se_plan(n: int, k: int) -> float:
    # BEGIN SOLUTION
    return float(np.sqrt((V["between"] + V["within"] / k) / n))
    # END SOLUTION


# %%
plans = [(420, 1), (420, 5), (420, 20), (840, 5), (2100, 1)]
try:
    print(pd.DataFrame([{"items": n, "samples": k, "calls": n * k, "se": round(se_plan(n, k), 4)} for n, k in plans])
          .to_string(index=False))
    W.check(se_plan(840, 5) < se_plan(420, 20), "doubling items beats quadrupling samples here")
except NotImplementedError:
    print("(se_plan is not written yet)")

# %% [markdown]
# **Look at** the calls column. Beyond about five samples the within-item part is small, and new items buy more
# precision per call. With clustering, new **documents** buy more than new items from the same documents.
#
# ## 5 · The sentence for the report (2')

# %%
r = table.round(3)
sentence = (f"Over five samples per item, Rafid passes {r.loc['every trial', 'estimate']:.1%} of items in every trial "
            f"and {r.loc['any trial', 'estimate']:.1%} in at least one; about "
            f"{V['within'] / (V['within'] + V['between']):.0%} of the variance of a single answer comes from asking again.")
print(sentence)

# %% [markdown]
# ## ✱ Stretch · Which items are flaky?
#
# An item that passes two or three times out of five is a candidate for a clearer reference answer, or for a
# grader that is unsure. List the documents with the most flaky items.

# %%
flaky = wide[(S.sum(axis=1) >= 2) & (S.sum(axis=1) <= 3)]
print(len(flaky), "flaky items;", flaky.doc.value_counts().head(5).to_dict())

# %% [markdown]
# ## Check yourself
#
# 1. Why can "passes in every trial" fall while the mean pass rate stays the same?
# 2. A colleague runs 20 samples per item to "tighten the interval". What do you tell them?
# 3. Which of the three numbers would you put in front of the release board for a customer assistant, and why?
#
# <details><summary>Answers</summary>
#
# 1. The mean counts passes; "every trial" counts items that never fail. More flipping items lower it with the
#    same number of passes.
# 2. Past about five samples the within-item variance is already divided down; new items, and above all new
#    documents, shrink the interval more for the same number of calls.
# 3. Usually every trial, beside the mean: a customer asks once, and a reliability claim is what a complaint tests.
#    State which one it is.
#
# </details>
