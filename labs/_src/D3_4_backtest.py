# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.4 · Eight candidates, one noise floor
#
# Day 3 · Session 4 (Back-testing criteria) · 25 min.
#
# The release board adopted criteria for Rafid in October 2025 and has seen eight candidates since. Some shipped
# and caused incidents; one was blocked although nothing about it was worse. You apply the criteria to the history
# as if they had been the gate, compare with what happened, and explain the block with an A/A run: the baseline
# evaluated against itself.
#
# **Reference state.** `data/backtest/criteria_v1.json`, `history.json` (what each candidate changed, whether it
# shipped, what followed), `candidates_items.csv` (600 items, 80 documents, three samples per item, baseline and
# candidate, for each of the eight) and `aa_items.csv` (the baseline run twice). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · The history of eight candidates (3')
# - [ ] 2 · Apply the criteria to each (8')
# - [ ] 3 · Would have shipped against what happened (5')
# - [ ] 4 · The noise floor from an A/A run (6')
# - [ ] 5 · One change to the criteria (3')
# - [ ] ✱ Stretch · How many samples per item would let C6 through?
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

BT = W.DATA / "backtest"
CRIT = W.read_json(BT / "criteria_v1.json")
HIST = pd.DataFrame(W.read_json(BT / "history.json")).set_index("candidate")
ITEMS = pd.read_csv(BT / "candidates_items.csv")
AA = pd.read_csv(BT / "aa_items.csv")
N_BOOT = W.pick(4000, 800)

# %% [markdown]
# ## 1 · The history (3')

# %%
print(HIST[["date", "change", "shipped", "outcome"]].to_string())
for c in CRIT["blocking"] + CRIT["advisory"]:
    print(c["id"], "|", c["test"])

# %% [markdown]
# ## 2 · Apply the criteria (8')
#
# ✏️ **Exercise** · `apply(cid)` returns a dict for one candidate: the paired interval of candidate minus baseline
# overall and in Arabic (item means over three samples, resampling documents with `W.paired_cluster_ci`), whether
# each of B1, B2, B3 and A1 passes, and `ship`: true when every blocking check passes.

# %%
def item_diff(df: pd.DataFrame) -> pd.DataFrame:
    w = df.pivot_table(index=["item_id", "doc", "language"], columns="config", values="passed", aggfunc="mean")
    return w.assign(d=w["candidate"] - w["baseline"]).reset_index()


def apply(cid: str) -> dict:
    # BEGIN SOLUTION
    w = item_diff(ITEMS[ITEMS.candidate == cid])
    ar = w[w.language == "ar"]
    all_ci = W.paired_cluster_ci(w.d, w.doc, n_boot=N_BOOT)
    ar_ci = W.paired_cluster_ci(ar.d, ar.doc, n_boot=N_BOOT)
    b = {c["id"]: c for c in CRIT["blocking"] + CRIT["advisory"]}
    res = {"all": all_ci, "ar": ar_ci,
           "B1": all_ci[1] > -b["B1"]["margin"], "B2": ar_ci[1] > -b["B2"]["margin"],
           "B3": HIST.loc[cid, "adversarial_new_failures"] <= b["B3"]["value"],
           "A1": HIST.loc[cid, "cost_change"] <= b["A1"]["value"]}
    res["ship"] = res["B1"] and res["B2"] and res["B3"]
    return res
    # END SOLUTION


# %%
try:
    R = {cid: apply(cid) for cid in HIST.index}
except NotImplementedError:
    ref = W.reference("backtest")
    R = {}
    for cid, v in ref["cis"].items():
        R[cid] = {"all": v["all"], "ar": v["ar"], "B1": v["all"][1] > -0.03, "B2": v["ar"][1] > -0.04,
                  "B3": HIST.loc[cid, "adversarial_new_failures"] == 0, "A1": HIST.loc[cid, "cost_change"] <= 0.10}
        R[cid]["ship"] = R[cid]["B1"] and R[cid]["B2"] and R[cid]["B3"]
table = pd.DataFrame({cid: {"all": f"{r['all'][0]:+.3f} ({r['all'][1]:+.3f}, {r['all'][2]:+.3f})",
                            "ar_lower": round(r["ar"][1], 3), "B1": r["B1"], "B2": r["B2"], "B3": r["B3"],
                            "A1": r["A1"], "would_ship": r["ship"]} for cid, r in R.items()}).T
print(table.to_string())

# %% [markdown]
# ## 3 · Would have shipped against what happened (5')
#
# ✏️ **Exercise** · `compare()` adds to each candidate what actually happened and a one-word `call`: `right` (the
# criteria agree with a good outcome or block a bad one), `false pass` (they ship what caused an incident),
# `false block` (they block a candidate with no real loss) or `unknown` (never shipped, so the outcome is unknown).

# %%
def compare() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for cid, r in R.items():
        h = HIST.loc[cid]
        bad = "incident:" in h.outcome
        if not h.shipped:
            call = "unknown"
        elif r["ship"] and bad:
            call = "false pass"
        elif not r["ship"] and not bad:
            call = "false block"
        else:
            call = "right"
        rows.append({"candidate": cid, "shipped": h.shipped, "outcome": h.outcome, "would_ship": r["ship"],
                     "advisory_A1": "pass" if r["A1"] else "fails", "call": call})
    return pd.DataFrame(rows).set_index("candidate")
    # END SOLUTION


# %%
try:
    cmp_ = compare()
    print(cmp_.to_string())
    W.check(not R["C2"]["ship"] and not R["C5"]["ship"], "both incidents would have been blocked (C2 by B2, C5 by B3)")
    W.check(cmp_.loc["C6", "call"] == "false block", "C6 is the false block")
    W.write_json(W.artifacts("lab-3-4") / "backtest.json", cmp_.reset_index().to_dict(orient="records"))
except NotImplementedError:
    print("(compare is not written yet) Expected: C2 and C5 blocked (incidents prevented), C6 blocked though it "
          "changed nothing that matters, C8 ships with advisory A1 failing.")

# %% [markdown]
# ## 4 · The noise floor (6')
#
# C6 reworded the greeting. Nothing it changed could plausibly cost three points, yet its lower bound fell below
# -0.03. Run the A/A comparison: the baseline against itself, same items, three fresh samples each. Its interval is
# what the evaluation reports when **nothing** changed: the noise floor.
#
# ✏️ **Exercise** · `noise_floor()` returns the A/A difference and interval, and its half-width.

# %%
def noise_floor() -> dict:
    # BEGIN SOLUTION
    w = AA.pivot_table(index=["item_id", "doc"], columns="config", values="passed", aggfunc="mean").reset_index()
    est, lo, hi = W.paired_cluster_ci(w["run2"] - w["run1"], w.doc, n_boot=N_BOOT)
    return {"est": est, "lo": lo, "hi": hi, "half_width": (hi - lo) / 2}
    # END SOLUTION


# %%
try:
    NF = noise_floor()
except NotImplementedError:
    a = W.reference("backtest")
    NF = {"est": a["aa"][0], "lo": a["aa"][1], "hi": a["aa"][2], "half_width": a["aa_half_width"]}
print(f"A/A: {NF['est']:+.3f} ({NF['lo']:+.3f}, {NF['hi']:+.3f}); half-width {NF['half_width']:.3f}; "
      f"B1 margin {CRIT['blocking'][0]['margin']}")
print(f"C6:  {R['C6']['all'][0]:+.3f} ({R['C6']['all'][1]:+.3f}, {R['C6']['all'][2]:+.3f})")
W.check(NF["half_width"] > 0.8 * CRIT["blocking"][0]["margin"], "the noise floor is almost as wide as the margin")

# %% [markdown]
# **Look at** the two numbers together. When the interval of an unchanged system is nearly as wide as the margin, a
# candidate with no real loss has a fair chance of a lower bound below it: the gate blocks noise.
#
# ## 5 · One change to the criteria (3')
#
# Write the one change you would propose to the board, and its cost. Choices: a wider margin, more samples or
# items so the noise floor shrinks, a rule that a block inside the noise floor triggers a re-run rather than a
# rejection. Each has a price; name it.

# %%
def proposal() -> str:
    # BEGIN SOLUTION
    return ("Keep the 3-point margin. A candidate whose only failure is a lower bound inside the A/A noise floor is "
            "re-run once, and judged on the pooled samples of both runs, before it is blocked. Then shrink the floor. "
            "Both sides of a paired comparison answer the same items, so item difficulty cancels and the A/A floor is "
            "the noise of asking again: about 11 samples per item, or about 2,000 items at three samples, would halve "
            "it for a similar number of calls. Grow the gate set to about 2,000 items in 270 documents over two "
            "quarters, because a real candidate's effect also varies from item to item, which only more items "
            "average out and which an A/A run cannot show.")
    # END SOLUTION


# %%
try:
    print(proposal())
except NotImplementedError:
    print("(no proposal yet)")

# %% [markdown]
# ## ✱ Stretch · Samples per item for C6
#
# The A/A run asks the same items on both sides, so each item's difficulty cancels in its difference (Day 2,
# pairing). What is left is the noise of asking again, which shrinks with more samples per item: the half-width
# scales like `sqrt(3 / k)`, and like `sqrt(600 / n)` with more items. How many samples per item bring it under half
# the margin? How many items at three samples? Which would you buy, given that a real candidate's effect also varies
# from item to item, a part that more samples cannot reduce and an A/A run cannot show?

# %%
hw3 = NF["half_width"]
for k in (3, 6, 10, 12):
    print(f"k={k:3d}: half-width about {hw3 * np.sqrt(3 / k):.4f}  ({600 * k * 2:,} calls for both runs)")
k_half = int(np.ceil(3 * (hw3 / 0.015) ** 2))
n_half = 600 * (hw3 / 0.015) ** 2
print(f"samples per item for half the margin: about {k_half} ({600 * k_half * 2:,} calls)")
print(f"items at k=3 for half the margin: about {n_half:,.0f} ({n_half * 3 * 2:,.0f} calls)")
# check the scaling on the data itself: one sample per item against three
one = AA[AA["sample"] == 1].pivot_table(index=["item_id", "doc"], columns="config", values="passed").reset_index()
_, lo1, hi1 = W.paired_cluster_ci(one["run2"] - one["run1"], one.doc, n_boot=N_BOOT)
print(f"measured: k=1 half-width {(hi1 - lo1) / 2:.4f} against k=3 {hw3:.4f}: repeats do shrink a paired floor")

# %% [markdown]
# ## Check yourself
#
# 1. The criteria would have prevented two incidents. Why is that not enough to adopt them as they are?
# 2. C3 was held by the board but would have shipped. Is that a false block of the board's, or unknown?
# 3. C8 would have shipped with an advisory failure on cost, and was rolled back for cost. Should A1 be blocking?
#
# <details><summary>Answers</summary>
#
# 1. A gate is judged on both errors. One false block in eight costs trust: teams learn to re-run until the gate
#    passes, which is worse than no gate. The noise floor has to be designed out.
# 2. Unknown: it never shipped, so nobody knows what it would have done. A back-test can say only that the criteria
#    would have let it through.
# 3. Perhaps for model changes, where cost moves most: a blocking cost ceiling per change class is a defensible
#    proposal. Making it blocking everywhere would block prompt fixes for a cost they do not change.
#
# </details>
