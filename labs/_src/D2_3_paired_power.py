# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14"]
# ///
# %% [markdown]
# # Lab 2.3 · Paired comparison and the next sample size
#
# Day 2 · Session 3 (Paired comparisons and power) · 25 min.
#
# Configuration B is Rafid with a rewritten instruction block. The director of customer channels wants to know whether it is better,
# and the head of the evaluation office wants to know how large an Arabic follow-up must be to detect a two-point improvement. Both
# configurations answered the same 420 items five times, so every item gives a paired difference.
#
# **Reference state.** `data/logs/rafid_items.csv`, configurations A and B. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Paired item differences (4')
# - [ ] 2 · Paired bootstrap over documents (6')
# - [ ] 3 · The unpaired interval, for contrast (4')
# - [ ] 4 · Sample size for a two-point effect in Arabic (8')
# - [ ] 5 · The sentence for the report (3')
# - [ ] ✱ Stretch · Power of the evaluation that was run
#
# AI policy: **AI-off** for the sample-size calculation by hand in step 4. AI-tutor for the rest.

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

import math
import numpy as np
import pandas as pd
from scipy import stats
import wadi as W

logs = pd.read_csv(W.DATA / "logs" / "rafid_items.csv")
items = (logs.pivot_table(index=["item_id", "doc", "language"], columns="config", values="passed", aggfunc="mean")
         .reset_index())
print(items.head())
N_BOOT = W.pick(4000, 800)

# %% [markdown]
# ## 1 · Paired differences (4')
#
# ✏️ **Exercise** · Add a column `d` = B minus A for every item, and print its mean and standard deviation.

# %%
def add_diff(df: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    return df.assign(d=df["B"] - df["A"])
    # END SOLUTION


# %%
try:
    items = add_diff(items)
except NotImplementedError:
    items = items.assign(d=items["B"] - items["A"])
print(f"mean difference {items.d.mean():+.4f}, sd {items.d.std(ddof=1):.4f}")

# %% [markdown]
# ## 2 · Paired bootstrap over documents (6')
#
# ✏️ **Exercise** · `boot_mean(values, clusters, n_boot, rng)`: draw as many documents as there are, with
# replacement; the mean of the values of the drawn items (an item counts once each time its document is drawn);
# repeat `n_boot` times; return the array of draws. Then take the 2.5% and 97.5% quantiles of the draws of `d`.

# %%
def boot_mean(values, clusters, n_boot: int, rng) -> np.ndarray:
    # BEGIN SOLUTION
    df = pd.DataFrame({"v": np.asarray(values, float), "c": np.asarray(clusters)})
    g = df.groupby("c")["v"]
    sums, counts = g.sum().to_numpy(), g.count().to_numpy()
    idx = rng.integers(0, len(sums), size=(n_boot, len(sums)))
    return sums[idx].sum(axis=1) / counts[idx].sum(axis=1)
    # END SOLUTION


# %%
rng = np.random.default_rng(405)
try:
    draws = boot_mean(items.d, items.doc, N_BOOT, rng)
except NotImplementedError:
    draws = W.cluster_boot_mean(items.d, items.doc, n_boot=N_BOOT)
paired = (float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975)))
print(f"paired: {items.d.mean():+.4f}  95% ({paired[0]:+.4f}, {paired[1]:+.4f})")
W.check(paired[0] > 0, "the paired interval excludes zero")

# %% [markdown]
# ## 3 · The unpaired interval (4')
#
# Throw the pairing away: bootstrap A's mean and B's mean independently and take the quantiles of the difference.

# %%
def unpaired(df, n_boot, rng):
    # BEGIN SOLUTION
    a = boot_mean(df.A, df.doc, n_boot, rng)
    b = boot_mean(df.B, df.doc, n_boot, rng)
    return float(np.quantile(b - a, 0.025)), float(np.quantile(b - a, 0.975))
    # END SOLUTION


# %%
try:
    un = unpaired(items, N_BOOT, np.random.default_rng(406))
except NotImplementedError:
    un = tuple(W.reference("paired_power")["unpaired_ci"])
print(f"unpaired: 95% ({un[0]:+.4f}, {un[1]:+.4f}), {(un[1] - un[0]) / (paired[1] - paired[0]):.1f} times wider")
W.check(un[0] < 0 < un[1], "unpaired, the same data cannot tell B from A")

# %% [markdown]
# **Look at** why: most of the spread of either mean comes from which documents were drawn, and that is shared by A
# and B. The paired difference cancels it.
#
# ## 4 · Sample size for a two-point effect in Arabic (8')
#
# The question from the head of the evaluation office: how many Arabic items does a follow-up need to detect a 2-point improvement (δ = 0.02) with a
# two-sided 5% test and 80% power?
#
# `n = (z₀.₉₇₅ + z₀.₈₀)² × s_d² / δ² × max(1, deff)`, with z₀.₉₇₅ = 1.96, z₀.₈₀ = 0.8416, s_d the standard deviation
# of the Arabic paired differences and deff the design effect of `d` on the Arabic items.
#
# **By hand first (AI-off).** With s_d = 0.244, δ = 0.02 and deff below 1: what is n? Write it in `hand_n()`.

# %%
def hand_n() -> int:
    # BEGIN SOLUTION
    return math.ceil((1.96 + 0.8416) ** 2 * 0.244 ** 2 / 0.02 ** 2)
    # END SOLUTION


def sample_size(d, clusters, delta=0.02, alpha=0.05, power=0.80) -> int:
    # BEGIN SOLUTION
    d = np.asarray(d, float)
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)
    naive = d.std(ddof=1) / np.sqrt(len(d))
    r = pd.Series(d - d.mean()).groupby(np.asarray(clusters)).sum()
    clustered = np.sqrt((r ** 2).sum()) / len(d)
    deff = max(1.0, (clustered / naive) ** 2)
    return math.ceil(z ** 2 * d.var(ddof=1) / delta ** 2 * deff)
    # END SOLUTION


# %%
ar = items[items.language == "ar"]
try:
    W.check(abs(hand_n() - 1169) <= 5, f"by hand: about 1,170 items (you wrote {hand_n()})")
except NotImplementedError:
    print("By hand: (1.96 + 0.8416)^2 x 0.244^2 / 0.02^2 = 7.85 x 0.0595 / 0.0004, about 1,170 items")
try:
    n_needed = sample_size(ar.d, ar.doc)
except NotImplementedError:
    n_needed = W.reference("paired_power")["arabic"]["n_for_2_points"]
print(f"Arabic items now: {len(ar)}; needed for a 2-point effect: {n_needed}")
W.check(n_needed > 5 * len(ar), "the follow-up needs several times today's Arabic items")

# %% [markdown]
# ## 5 · The sentence for the report (3')

# %%
sentence = (f"On 420 paired items, B's pass rate is {items.d.mean() * 100:+.1f} points against A's (95% interval "
            f"{paired[0] * 100:+.1f} to {paired[1] * 100:+.1f} points, paired, resampling 60 documents). To detect a 2-point Arabic improvement with 80% power "
            f"a follow-up needs about {n_needed:,} Arabic items, against {len(ar)} today.")
print(sentence)
W.write_json(W.artifacts("lab-2-3") / "result.json", {"paired": paired, "unpaired": un, "n_needed": n_needed,
                                                       "sentence": sentence})

# %% [markdown]
# ## ✱ Stretch · Power of the evaluation that was run
#
# With today's Arabic items and their s_d, what was the power to detect a 2-point effect?
# `power = Φ(δ √n / s_d − z₀.₉₇₅)`.

# %%
sd_ar = ar.d.std(ddof=1)
print(f"power for 2 points with {len(ar)} Arabic items: {stats.norm.cdf(0.02 * np.sqrt(len(ar)) / sd_ar - 1.96):.0%}")

# %% [markdown]
# ## Check yourself
#
# 1. Why is the paired interval so much narrower than the unpaired one on the same data?
# 2. Why use max(1, deff) and not the design effect itself when it is below 1?
# 3. About 1,170 Arabic items is more than Rafid's whole suite. Name two ways to make the follow-up cheaper.
#
# <details><summary>Answers</summary>
#
# 1. Item difficulty is shared by A and B. Pairing subtracts it, so only the change and the sampling noise remain.
# 2. A design effect below 1 on one sample can be chance; assuming clustering helps would undersize the follow-up.
#    The conservative choice costs a few items.
# 3. More samples per item (they shrink s_d), a larger minimum effect if the board accepts it, or items spread over
#    more documents. Each choice is stated before the follow-up runs.
#
# </details>
