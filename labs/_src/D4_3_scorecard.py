# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 4.3 · A one-page scorecard
#
# Day 4 · Session 3 (Scorecards with uncertainty) · 25 min.
#
# Rafid 3.2 moves the assistant from Model Q to Model P. The evaluation has run: 600 items from 100 documents of the
# tariff book, three samples each, baseline and candidate. The board meets on Thursday and reads one page. You
# compute the intervals overall and by slice, apply the criteria fixed in October, add cost per task and per
# successful task, and write the page with its residual risk and limits.
#
# **Reference state.** `data/release/rafid_3_2_items.csv` (3,600 graded samples, **synthetic**),
# `rafid_3_2_change.json` (what changed, and the evaluation's limits) and `criteria_rafid_v2.json`. Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · The release and its criteria (3')
# - [ ] 2 · Intervals overall and by slice (7')
# - [ ] 3 · The criteria verdict (4')
# - [ ] 4 · Cost per task and per successful task (4')
# - [ ] 5 · Residual risk, limits and the page (7')
# - [ ] ✱ Stretch · The same page for a reader on a phone
#
# AI policy: AI-tutor. The page is yours to sign: write its sentences yourself.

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

import pandas as pd
import wadi as W

REL = W.DATA / "release"
ITEMS = pd.read_csv(REL / "rafid_3_2_items.csv")
CHANGE = W.read_json(REL / "rafid_3_2_change.json")
CRIT = W.read_json(REL / "criteria_rafid_v2.json")
N_BOOT = W.pick(4000, 800)

# %% [markdown]
# ## 1 · The release and its criteria (3')

# %%
for k, v in CHANGE.items():
    print(f"{k:18s} {v}")
for c in CRIT["blocking"] + CRIT["advisory"]:
    print(c)

# %% [markdown]
# **Look at** A2. It is advisory, but its failure is not free: the release may ship only with a condition for that
# slice, signed by the system owner and the chief risk officer.
#
# ## 2 · Intervals overall and by slice (7')
#
# ✏️ **Exercise** · `results()` returns a table with one row per slice: `All`, `Arabic`, `English`, and each
# language and customer group (`ar/residential`, ...). Columns: `items`, `est`, `lo`, `hi`: the paired difference in
# pass rate (candidate minus baseline, item means over three samples) and its 95% interval resampling documents
# (`W.paired_cluster_ci`).

# %%
W_ = ITEMS.pivot_table(index=["item_id", "doc", "language", "group"], columns="config", values="passed",
                       aggfunc="mean").reset_index()
W_["d"] = W_.candidate - W_.baseline


def results() -> pd.DataFrame:
    # BEGIN SOLUTION
    sl = {"All": W_, "Arabic": W_[W_.language == "ar"], "English": W_[W_.language == "en"]}
    for lang in ("ar", "en"):
        for grp in ("residential", "commercial", "priority_care"):
            sl[f"{lang}/{grp}"] = W_[(W_.language == lang) & (W_.group == grp)]
    rows = []
    for name, df in sl.items():
        est, lo, hi = W.paired_cluster_ci(df.d, df.doc, n_boot=N_BOOT)
        rows.append({"slice": name, "items": len(df), "est": est, "lo": lo, "hi": hi})
    return pd.DataFrame(rows).set_index("slice")
    # END SOLUTION


# %%
try:
    RES = results()
except NotImplementedError:
    ref = W.reference("release")
    rows = {"All": ref["all"], "Arabic": ref["ar"], "English": ref["en"]}
    rows.update({k: v["ci"] for k, v in ref["slices"].items()})
    RES = pd.DataFrame(rows, index=["est", "lo", "hi"]).T
    RES.insert(0, "items", [600, 345, 255] + [v["n"] for v in ref["slices"].values()])
    print("(safety net: the reference intervals)")
print((RES[["est", "lo", "hi"]] * 100).round(1).join(RES["items"]).to_string())
W.check(RES.loc["ar/priority_care", "est"] < 0 < RES.loc["All", "lo"],
        "better overall, worse for Arabic priority-care customers")

# %% [markdown]
# **Look at** the widths. Fifty-three priority-care items in Arabic give an interval about four times as wide as
# the overall one. The scorecard must show that width: a point estimate of -6 points alone would read as a finding,
# and +3 overall alone would hide it. Your bounds may differ from the scorecard the board received
# (`scorecard_reference.md`) by a few tenths of a point: the bootstrap draws differ, the estimates do not.
#
# ## 3 · The criteria verdict (4')
#
# ✏️ **Exercise** · `verdict()` returns a dict: `B1` and `B2` (pass when the lower bound is above minus the margin),
# `A2_flags` (the language and group slices with at least 40 items whose estimate is a loss and whose lower bound is
# below minus the margin), and `decision`: `ship`, `ship with conditions` (blocking pass, A2 flags something) or
# `blocked`.

# %%
def verdict() -> dict:
    # BEGIN SOLUTION
    b = {c["id"]: c for c in CRIT["blocking"] + CRIT["advisory"]}
    v = {"B1": bool(RES.loc["All", "lo"] > -b["B1"]["margin"]),
         "B2": bool(RES.loc["Arabic", "lo"] > -b["B2"]["margin"])}
    groups = RES.loc[[i for i in RES.index if "/" in i]]
    v["A2_flags"] = [s for s, r in groups.iterrows()
                     if r["items"] >= 40 and r.est < 0 and r.lo < -b["A2"]["margin"]]
    v["decision"] = ("blocked" if not (v["B1"] and v["B2"]) else
                     "ship with conditions" if v["A2_flags"] else "ship")
    return v
    # END SOLUTION


# %%
try:
    V = verdict()
except NotImplementedError:
    V = {"B1": True, "B2": True, "A2_flags": ["ar/priority_care"], "decision": "ship with conditions"}
    print("(safety net: the reference verdict)")
print(V)
W.check(V["decision"] == "ship with conditions" and V["A2_flags"] == ["ar/priority_care"],
        "ship with a condition for Arabic priority-care customers")

# %% [markdown]
# ## 4 · Cost per task and per successful task (4')
#
# The candidate is cheaper per conversation. What the utility buys is a correct answer: divide cost per conversation
# by the pass rate.
#
# ✏️ **Exercise** · `costs()` returns, for `baseline` and `candidate`, the pass rate, the cost per task and the cost
# per successful task.

# %%
def costs() -> pd.DataFrame:
    # BEGIN SOLUTION
    g = ITEMS.groupby("config").agg(pass_rate=("passed", "mean"), cost_per_task=("cost_sar", "mean"))
    g["cost_per_success"] = g.cost_per_task / g.pass_rate
    return g
    # END SOLUTION


# %%
try:
    COST = costs()
except NotImplementedError:
    ref = W.reference("release")
    COST = pd.DataFrame({"pass_rate": [ref["pass_baseline"], ref["pass_candidate"]],
                         "cost_per_task": ref["cost_per_task"], "cost_per_success": ref["cost_per_success"]},
                        index=["baseline", "candidate"])
print(COST.round(4).to_string())

# %% [markdown]
# ## 5 · Residual risk, limits and the page (7')
#
# One page: what changed, the decision the criteria give, the table with intervals, cost, the residual risk in plain
# words, the condition, and the limits of the evaluation. Every number on it comes from the cells above.
#
# ✏️ **Exercise** · `page()` returns the scorecard as Markdown. Keep it under 45 lines.

# %%
def pts(x: float) -> str:
    return f"{x * 100:+.1f}"


def page() -> str:
    # BEGIN SOLUTION
    L = ["# Rafid 3.2: release scorecard", "",
         f"**Decision under criteria v2: {V['decision']}.** {CHANGE['what']} Tier 1. Owner: {CHANGE['owner']}. "
         f"{CHANGE['items']} items, {CHANGE['samples_per_item']} samples each, {CHANGE['documents']} documents. "
         "Intervals: 95%, paired, resampling documents.", "",
         "| Slice | Items | Change in pass rate | 95% interval |", "|---|---|---|---|"]
    for s, r in RES.iterrows():
        L.append(f"| {s} | {int(r['items'])} | {pts(r.est)} points | {pts(r.lo)} to {pts(r.hi)} |")
    pc = RES.loc["ar/priority_care"]
    L += ["", f"Blocking checks: overall and Arabic pass (lower bounds {pts(RES.loc['All', 'lo'])} and "
              f"{pts(RES.loc['Arabic', 'lo'])} points, margins 3 and 4).", "",
          f"Cost per conversation: SAR {COST.loc['baseline', 'cost_per_task']:.3f} to SAR "
          f"{COST.loc['candidate', 'cost_per_task']:.3f}. Cost per successful conversation: SAR "
          f"{COST.loc['baseline', 'cost_per_success']:.3f} to SAR {COST.loc['candidate', 'cost_per_success']:.3f}.", "",
          f"**Residual risk.** Arabic-speaking priority-care customers may get more wrong answers. The estimate is "
          f"{pts(pc.est)} points and the interval runs from {pts(pc.lo)} to {pts(pc.hi)}: a drop larger than the "
          "4-point margin cannot be ruled out, and neither can no change.", "",
          "**Condition.** Arabic priority-care conversations are routed to the current model until 150 more "
          "priority-care items in Arabic are evaluated; signed by the system owner and the chief risk officer.", "",
          "**Limits.** " + "; ".join(CHANGE["evaluation_limits"]).capitalize() + ".", ""]
    return "\n".join(L)
    # END SOLUTION


# %%
try:
    PAGE = page()
    print(PAGE)
    W.check(len(PAGE.splitlines()) <= 45, f"one page ({len(PAGE.splitlines())} lines)")
    W.check(all(s in PAGE for s in RES.index), "every slice is on the page")
    W.check("Residual risk" in PAGE and "Limits" in PAGE, "residual risk and limits are stated")
    (W.artifacts("lab-4-3") / "scorecard.md").write_text(PAGE, encoding="utf-8")
except NotImplementedError:
    print("(page is not written yet) Compare with data/release/scorecard_reference.md, which Lab 4.4 uses.")

# %% [markdown]
# **Look at** the condition. It is what turns the A2 flag into a decision the board can sign: who is protected,
# how, until when, and what evidence ends it.
#
# ## ✱ Stretch · The same page for a reader on a phone
#
# The chief risk officer reads board papers on her phone. Rewrite the page so the table has at most three columns and the
# decision and the residual risk come before it. What do you drop, and does the page still say how uncertain the
# priority-care result is?

# %% [markdown]
# ## Check yourself
#
# 1. The overall result is +3 points with an interval clear of zero. Why is the decision not simply "ship"?
# 2. Why is cost per successful conversation the better number for the board than cost per conversation?
# 3. Name one limit of this evaluation that the interval does not capture.
#
# <details><summary>Answers</summary>
#
# 1. The criteria fixed in October include an advisory check on language and customer-group slices. The Arabic
#    priority-care slice fails it, so the release ships only with a condition for that slice.
# 2. A cheaper model that answers fewer questions correctly can cost more per answer that helps a customer. Here
#    both fall, which is a stronger case.
# 3. The items are synthetic questions written from the tariff book, not real chats, and there is no voice channel.
#    The interval measures sampling noise, not the gap between the test and production.
#
# </details>
