# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.4 · Correcting a grader
#
# Day 2 · Session 4 (Graders are instruments) · 25 min.
#
# October's Rafid evaluation was graded by a model grader only: cheap, fast, and wrong some of the time. The
# evaluation office keeps 200 items graded by both the grader and trained people. You measure the grader's
# sensitivity and specificity in each language, correct October's pass rates, and carry the uncertainty of both data
# sets into one interval.
#
# **Reference state.** `data/logs/rafid_graded.csv` (420 items, the grader's verdict) and
# `data/logs/grader_calibration.csv` (200 items, people and grader). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Sensitivity and specificity per language (6')
# - [ ] 2 · By hand: the correction for Arabic (4')
# - [ ] 3 · The corrected pass rate in code (4')
# - [ ] 4 · An interval that includes the calibration set (8')
# - [ ] 5 · The sentence for the report (3')
# - [ ] ✱ Stretch · How many calibration items would halve the interval?
#
# AI policy: **AI-off** for step 2. AI-tutor for the rest.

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

graded = pd.read_csv(W.DATA / "logs" / "rafid_graded.csv")
cal = pd.read_csv(W.DATA / "logs" / "grader_calibration.csv")
print(graded.groupby("language").grader_pass.agg(["count", "mean"]).round(4))
print(pd.crosstab([cal.language, cal.human_pass], cal.grader_pass))

# %% [markdown]
# ## 1 · Sensitivity and specificity (6')
#
# Sensitivity: of the answers people pass, the share the grader passes. Specificity: of the answers people fail,
# the share the grader fails. People are the reference here, and the registry records when they were last measured.
#
# ✏️ **Exercise** · `rates(cal)` returns a table indexed by language with `sensitivity` and `specificity`.

# %%
def rates(c: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = {}
    for lang, g in c.groupby("language"):
        out[lang] = {"sensitivity": g[g.human_pass == 1].grader_pass.mean(),
                     "specificity": 1 - g[g.human_pass == 0].grader_pass.mean()}
    return pd.DataFrame(out).T
    # END SOLUTION


# %%
try:
    R = rates(cal)
except NotImplementedError:
    ref = W.reference("grader_correction")
    R = pd.DataFrame({k: {"sensitivity": v["sensitivity"], "specificity": v["specificity"]} for k, v in ref.items()}).T
print(R.round(4))
W.check(R.loc["ar", "specificity"] < R.loc["en", "specificity"] - 0.15, "the grader is lenient on Arabic failures")

# %% [markdown]
# ## 2 · By hand: Arabic (4')
#
# **AI-off.** The observed rate mixes true passes the grader keeps and true failures it lets through:
# `observed = sens × π + (1 − spec) × (1 − π)`. Solve for π (Rogan and Gladen, 1978):
# `π = (observed + spec − 1) / (sens + spec − 1)`.
#
# With observed 0.755, sensitivity 0.910 and specificity 0.636, what is π? Return it from `hand_pi()`, to 3 places.

# %%
def hand_pi() -> float:
    # BEGIN SOLUTION
    return round((0.755 + 0.636 - 1) / (0.910 + 0.636 - 1), 3)
    # END SOLUTION


# %%
try:
    W.check(abs(hand_pi() - 0.716) < 0.003, f"by hand: {hand_pi()}")
except NotImplementedError:
    print("By hand: (0.755 + 0.636 - 1) / (0.910 + 0.636 - 1) = 0.391 / 0.546 = 0.716")

# %% [markdown]
# ## 3 · The corrected pass rate (4')
#
# ✏️ **Exercise** · `correct(observed, sens, spec)`, clipped to [0, 1]. Apply it per language.

# %%
def correct(observed: float, sens: float, spec: float) -> float:
    # BEGIN SOLUTION
    return float(min(1.0, max(0.0, (observed + spec - 1) / (sens + spec - 1))))
    # END SOLUTION


# %%
obs = graded.groupby("language").grader_pass.mean()
try:
    corr = pd.Series({l: correct(obs[l], R.loc[l, "sensitivity"], R.loc[l, "specificity"]) for l in obs.index})
except NotImplementedError:
    corr = pd.Series({k: v["corrected"] for k, v in W.reference("grader_correction").items()})
print(pd.DataFrame({"observed": obs, "corrected": corr}).round(4))
W.check(corr["ar"] < obs["ar"] and corr["en"] > obs["en"], "correction lowers Arabic and raises English")

# %% [markdown]
# **Look at** the two languages. The grader reports them as equal; corrected, English is about eight points ahead.
# A dashboard of grader verdicts would have hidden the Arabic gap Day 1 asked you to slice for.
#
# ## 4 · An interval that includes the calibration set (8')
#
# Both inputs are samples: October's 420 items and the 200 calibration items. A bootstrap that redraws only the
# October items pretends the grader's error rates are known exactly.
#
# ✏️ **Exercise** · `corrected_ci(lang, n_boot, rng)`: in each draw, resample the language's calibration items with
# replacement and recompute sensitivity and specificity; resample October's items **by document** and recompute
# the observed rate; correct. Return the 2.5% and 97.5% quantiles.

# %%
N_BOOT = W.pick(3000, 600)


def corrected_ci(lang: str, n_boot: int, rng) -> tuple[float, float]:
    # BEGIN SOLUTION
    c = cal[cal.language == lang].reset_index(drop=True)
    g = graded[graded.language == lang]
    obs_draws = W.cluster_boot_mean(g.grader_pass, g.doc, n_boot=n_boot, seed=int(rng.integers(1 << 30)))
    out = []
    for b in range(n_boot):
        cc = c.iloc[rng.integers(0, len(c), len(c))]
        se = cc[cc.human_pass == 1].grader_pass.mean()
        sp = 1 - cc[cc.human_pass == 0].grader_pass.mean()
        out.append(correct(obs_draws[b], se, sp))
    return float(np.quantile(out, 0.025)), float(np.quantile(out, 0.975))
    # END SOLUTION


# %%
rng = np.random.default_rng(405)
ci = {}
try:
    for lang in ("ar", "en"):
        ci[lang] = corrected_ci(lang, N_BOOT, rng)
        print(f"{lang}: corrected {corr[lang]:.3f}  95% ({ci[lang][0]:.3f}, {ci[lang][1]:.3f})")
    only_obs = W.cluster_boot_mean(graded[graded.language == "ar"].grader_pass, graded[graded.language == "ar"].doc,
                                   n_boot=N_BOOT)
    ar_obs_only = [correct(o, R.loc["ar", "sensitivity"], R.loc["ar", "specificity"]) for o in only_obs]
    lo, hi = np.quantile(ar_obs_only, [0.025, 0.975])
    print(f"ar, error rates treated as exact: ({lo:.3f}, {hi:.3f})")
    W.check(ci["ar"][1] - ci["ar"][0] > hi - lo, "counting the calibration set widens the interval")
except NotImplementedError:
    print("(corrected_ci is not written yet)")

# %% [markdown]
# ## 5 · The sentence for the report (3')

# %%
if ci:
    sentence = (f"Corrected for the grader's measured error (sensitivity {R.loc['ar', 'sensitivity']:.2f}, specificity "
                f"{R.loc['ar', 'specificity']:.2f} in Arabic, from 100 human-labelled items), Rafid passes "
                f"{corr['ar']:.1%} of Arabic items (95% interval {ci['ar'][0]:.1%} to {ci['ar'][1]:.1%}) and "
                f"{corr['en']:.1%} of English items ({ci['en'][0]:.1%} to {ci['en'][1]:.1%}); the grader alone reports "
                f"{obs['ar']:.1%} and {obs['en']:.1%}.")
    print(sentence)
    W.write_json(W.artifacts("lab-2-4") / "result.json", {"corrected": corr.to_dict(), "ci": ci, "sentence": sentence})

# %% [markdown]
# ## ✱ Stretch · Calibration items and the width of the interval
#
# Rerun step 4 with the calibration set duplicated four times (as if you had 400 Arabic calibration items with the
# same rates). How much narrower is the interval, and which input now dominates it?

# %% [markdown]
# ## Check yourself
#
# 1. The grader passes 75.5% of Arabic answers. Why is that not Rafid's Arabic pass rate?
# 2. When does the correction become unstable?
# 3. Where does the registry record from Lab 1.4 meet this lab?
#
# <details><summary>Answers</summary>
#
# 1. The grader lets through about a third of the Arabic failures it sees; the observed rate is inflated by them.
# 2. When sensitivity + specificity − 1 approaches 0, a grader no better than chance: the denominator shrinks and
#    small errors in the inputs swing the result. Below about 0.5 the grader needs recalibrating, not correcting.
# 3. The grader is registered like a dataset: prompt version, model, calibration set, rates per language and the
#    date they were measured. A changed grader prompt invalidates the rates.
#
# </details>
