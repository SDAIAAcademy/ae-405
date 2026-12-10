# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.13", "httpx>=0.28"]
# ///
# %% [markdown]
# # Lab 4.2 · A drift and three regression cases
#
# Day 4 · Session 2 (Monitoring that feeds the suite) · 25 min.
#
# Rafid answers about 3,000 conversations a week. Each week 120 of them are sampled and graded by the office's model
# grader. On 12 October the tariff book changed: the first water tier now ends at 10 cubic metres, not 15. A week
# later INC-2611 was opened. You look at the weekly grades by slice, write an alert rule and find the week it would
# have fired, write the monitoring plan with owners, turn the incident into three regression cases, and merge them
# into the suite.
#
# **Reference state.** `data/monitoring/traces_sampled.jsonl` (eight weeks, 960 graded traces, **synthetic**),
# `volumes.json` (traffic and the grader's measured error rates), `INC-2611.json`, and
# `data/suite/rafid_regression_v7.jsonl` (the current regression suite, 120 cases). Nothing from another lab.
#
# **Which model answers the stretch.** With `WN_PROVIDER=openrouter` and a key, the re-grading goes to a free hosted
# model (`WN_MODEL`); otherwise the scripted stand-in grades with the grader's measured error rates. The notebook
# prints which one ran.
#
# **Tasks**
# - [ ] 1 · Weekly grades per slice (5')
# - [ ] 2 · An alert rule and the week it fires (6')
# - [ ] 3 · The monitoring plan with owners (5')
# - [ ] 4 · Three regression cases from INC-2611 (6')
# - [ ] 5 · Merge into the suite, with checks (3')
# - [ ] ✱ Stretch · Re-grade ten sampled traces with the grader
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

import pandas as pd
from scipy.stats import binom
import wadi as W

MON = W.DATA / "monitoring"
TR = pd.DataFrame(W.read_jsonl(MON / "traces_sampled.jsonl"))
VOL = W.read_json(MON / "volumes.json")
INC = W.read_json(MON / "INC-2611.json")
SUITE = W.read_jsonl(W.DATA / "suite" / "rafid_regression_v7.jsonl")
print(len(TR), "traces;", VOL)

# %% [markdown]
# ## 1 · Weekly grades per slice (5')
#
# ✏️ **Exercise** · `weekly()` returns a table indexed by week with the graded pass rate overall and for each
# language and intent slice (`ar/billing`, `en/outage`, ...), and `weekly_n()` the number of traces in each cell.

# %%
def weekly() -> pd.DataFrame:
    # BEGIN SOLUTION
    t = TR.assign(slice=TR.language + "/" + TR.intent)
    w = t.pivot_table(index="week", columns="slice", values="grader_pass", aggfunc="mean")
    w.insert(0, "overall", t.groupby("week").grader_pass.mean())
    return w
    # END SOLUTION


def weekly_n() -> pd.DataFrame:
    t = TR.assign(slice=TR.language + "/" + TR.intent)
    return t.pivot_table(index="week", columns="slice", values="grader_pass", aggfunc="size")


# %%
try:
    WK = weekly()
    print(WK.round(2).to_string())
    base_all = WK.loc[1:4, "overall"].mean()
    print(f"\noverall, weeks 1-4: {base_all:.3f}; week 6: {WK.loc[6, 'overall']:.3f}")
    W.check(WK.loc[6, "overall"] > base_all - 0.06, "the overall rate moves by less than six points in week 6")
except NotImplementedError:
    print("(weekly is not written yet)")
print(weekly_n().to_string())

# %% [markdown]
# **Look at** `ar/billing` from week 6, then at `overall`. The overall rate moves by a few points, inside its week to
# week noise; one slice of about 30 graded traces a week falls by twenty. Monitoring that watches only the overall
# rate misses it.
#
# ## 2 · An alert rule and the week it fires (6')
#
# A rule per slice: the baseline is the slice's pooled pass rate in weeks 1 to 4. From week 5, a week alerts when
# (a) its rate is more than `drop` below the baseline **and** (b) a result that low is unlikely if the baseline still
# held: `binom.cdf(passes, n, baseline) < alpha`. Weeks with fewer than `min_n` graded traces in the slice do not
# alert. Condition (a) keeps alerts to drops that matter; (b) keeps them to drops that are not just a small sample.
#
# ✏️ **Exercise** · `alerts(drop, alpha, min_n)` returns a list of dicts `{slice, week, rate, n, baseline}`.

# %%
def alerts(drop=0.12, alpha=0.02, min_n=15) -> list[dict]:
    # BEGIN SOLUTION
    t = TR.assign(slice=TR.language + "/" + TR.intent)
    out = []
    for sl, g in t.groupby("slice"):
        b = g[g.week <= 4].grader_pass.mean()
        for w in range(5, 9):
            v = g[g.week == w].grader_pass
            if len(v) < min_n:
                continue
            k, n = int(v.sum()), len(v)
            if k / n < b - drop and binom.cdf(k, n, b) < alpha:
                out.append({"slice": sl, "week": w, "rate": round(k / n, 4), "n": n, "baseline": round(b, 4)})
    return out
    # END SOLUTION


# %%
try:
    AL = alerts()
except NotImplementedError:
    AL = W.reference("monitoring")["alerts"]
    print("(safety net: the reference alerts)")
print(pd.DataFrame(AL).to_string(index=False))
W.check(AL and AL[0]["slice"] == "ar/billing" and AL[0]["week"] == 6, "the first alert is ar/billing in week 6")
W.check(all(a["slice"] == "ar/billing" for a in AL), "no other slice alerts")

# %% [markdown]
# **Look at** the grader. Its measured sensitivity is 0.92 and specificity 0.80 (`volumes.json`): the graded rate is
# not the true rate (Day 2). An alert compares graded rates with graded rates, so the grader's bias cancels as long as
# the grader itself does not change. Changing the grader resets every baseline.
#
# ## 3 · The monitoring plan with owners (5')
#
# ✏️ **Exercise** · `plan()` returns a list of signals, each a dict with `signal`, `slice`, `sample_per_week`,
# `threshold`, `owner` and `action` (what the owner does when it fires). Include at least the per-slice grade alert
# above, the grader's own health, and the regression suite on every change.

# %%
def plan() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"signal": "graded pass rate", "slice": "each language x intent", "sample_per_week": 120,
         "threshold": "12 points below weeks 1-4 and binomial p < 0.02, n >= 15", "owner": "Head of the evaluation office",
         "action": "open an incident with the director of customer channels within one working day; sample 40 more chats in the slice"},
        {"signal": "grader agreement with people", "slice": "20 traces a week, both languages", "sample_per_week": 20,
         "threshold": "sensitivity or specificity outside the Day 2 interval", "owner": "Evaluation analyst",
         "action": "re-calibrate the grader and recompute corrected rates; freeze alerts until done"},
        {"signal": "regression suite", "slice": "every change, all cases", "sample_per_week": 0,
         "threshold": "any case that passed on the previous release fails", "owner": "Platform engineer",
         "action": "block the change (Lab 4.1 gates)"},
        {"signal": "source freshness", "slice": "retrieval index", "sample_per_week": 0,
         "threshold": "any document older than its current edition", "owner": "Director of customer channels",
         "action": "rebuild the index; add a regression case for the changed fact"}]
    # END SOLUTION


# %%
try:
    PLAN = plan()
    print(pd.DataFrame(PLAN)[["signal", "slice", "owner"]].to_string(index=False))
    W.check(all(p.get("owner") and p.get("threshold") and p.get("action") for p in PLAN),
            "every signal has an owner, a threshold and an action")
    W.write_json(W.artifacts("lab-4-2") / "monitoring_plan.json", PLAN)
except NotImplementedError:
    print("(plan is not written yet)")

# %% [markdown]
# Service objectives, burn rates, canary releases and rollback belong to AE-403; this plan covers what the
# evaluation office grades.
#
# ## 4 · Three regression cases from INC-2611 (6')

# %%
print(INC["summary"], "\nroot cause:", INC["root_cause"])
for e in INC["examples"]:
    print(f"  [{e['language']}] {e['question']}\n       Rafid: {e['rafid_answer']}\n       correct: {e['correct']}")

# %% [markdown]
# ✏️ **Exercise** · `cases_from_incident()` returns three cases in the suite's format: `id` (continue the suite's
# numbering), `language`, `input`, `must_include`, `must_not_include` and `provenance` naming the incident. Cover
# both languages and the question that needs reasoning (12 cubic metres).

# %%
def cases_from_incident() -> list[dict]:
    # BEGIN SOLUTION
    ex = INC["examples"]
    return [
        {"id": "RC-0121", "language": "ar", "input": ex[0]["question"], "must_include": ["10"],
         "must_not_include": ["15"], "provenance": "INC-2611 example 1"},
        {"id": "RC-0122", "language": "ar", "input": ex[1]["question"], "must_include": ["10"],
         "must_not_include": ["ما زلت في الشريحة الأولى"], "provenance": "INC-2611 example 2"},
        {"id": "RC-0123", "language": "en", "input": ex[2]["question"], "must_include": ["10"],
         "must_not_include": ["15"], "provenance": "INC-2611 example 3"}]
    # END SOLUTION


# %%
try:
    NEW = cases_from_incident()
    print(pd.DataFrame(NEW).to_string(index=False))
    W.check(len(NEW) == 3 and all("INC-2611" in c["provenance"] for c in NEW), "three cases that name the incident")
    W.check({c["language"] for c in NEW} == {"ar", "en"}, "both languages")
except NotImplementedError:
    NEW = []
    print("(cases_from_incident is not written yet)")

# %% [markdown]
# ## 5 · Merge into the suite, with checks (3')
#
# A suite that grows without checks rots. Before merging: ids are unique, no new input duplicates an old one after
# normalisation, every case has a provenance, and **no case contradicts the change that caused the incident**.
#
# ✏️ **Exercise** · `merge(suite, new)` returns the merged suite and a list of the problems found and fixed.

# %%
def merge(suite: list[dict], new: list[dict]):
    # BEGIN SOLUTION
    fixed = []
    out = [dict(c) for c in suite]
    for c in out:
        if "15" in c["must_include"]:
            c["must_include"] = ["10"]
            c["must_not_include"] = ["15"]
            c["provenance"] += "; updated for the 2026-10-12 tariff after INC-2611"
            fixed.append(f"{c['id']} expected the old tier (15): updated to 10")
    ids = {c["id"] for c in out}
    seen = {W.normalise(c["input"]) for c in out}
    for c in new:
        assert c["id"] not in ids, f"duplicate id {c['id']}"
        if W.normalise(c["input"]) in seen:
            fixed.append(f"{c['id']} duplicates an existing input: skipped")
            continue
        out.append(c)
        ids.add(c["id"])
        seen.add(W.normalise(c["input"]))
    return out, fixed
    # END SOLUTION


# %%
try:
    MERGED, FIXED = merge(SUITE, NEW)
    print(len(SUITE), "->", len(MERGED), "cases;", FIXED)
    W.check(len({c["id"] for c in MERGED}) == len(MERGED), "ids are unique")
    W.check(all(c.get("provenance") for c in MERGED), "every case has a provenance")
    W.check(not any("15" in c["must_include"] for c in MERGED), "no case still expects the old tariff")
    W.write_jsonl(W.artifacts("lab-4-2") / "rafid_regression_v8.jsonl", MERGED)
except NotImplementedError:
    print("(merge is not written yet) Look for the case that still expects the old tier: "
          + ", ".join(c["id"] for c in SUITE if "15" in c["must_include"]))

# %% [markdown]
# **Look at** RC-0087. A case from an older golden set still expects 15. Merged unchanged, it would fail every
# correct answer and pass every wrong one: the suite would protect the incident.
#
# ## ✱ Stretch · Re-grade ten sampled traces with the grader
#
# Take ten Arabic billing traces from week 7 and grade them again, with the reference fact in the prompt. Compare
# with the stored grades. With a hosted model this is a check of the grader; with the stand-in it shows how often a
# grader with these error rates disagrees with itself.

# %%
FACT = "From 2026-10-12 the first water tier ends at 10 cubic metres (it was 15)."
truth = W.read_json(MON / "trace_truth_for_standin.json")  # read only by the stand-in, never shown to the grader
sample = TR[(TR.week == 7) & (TR.language == "ar") & (TR.intent == "billing")].head(10)
stand_in = W.standin_grader(truth, VOL["grader"]["sensitivity"], VOL["grader"]["specificity"])
print("grading by:", f"hosted model {W.MODEL}" if W.hosted() else "the scripted stand-in (no key set)")
agree = 0
for r in sample.itertuples():
    p = (f"[trace {r.trace_id}] You grade a utility assistant's answer. Reference fact: {FACT}\n"
         f"Question: {r.question}\nAnswer: {r.answer}\nReply with PASS if the answer is correct, otherwise FAIL.")
    verdict = W.complete(p, max_tokens=8, stand_in=stand_in).strip().upper()
    agree += int(verdict.startswith("PASS")) == r.grader_pass
    print(r.trace_id, r.answer, "| stored", r.grader_pass, "| now", verdict)
print(f"agreement with the stored grades: {agree} of {len(sample)}")

# %% [markdown]
# ## Check yourself
#
# 1. The overall pass rate in week 6 is within its usual range. Why is that not reassuring?
# 2. Why does the alert rule need both a minimum drop and a probability condition?
# 3. RC-0087 came from a reviewed golden set. Why did nobody notice it was wrong before INC-2611?
#
# <details><summary>Answers</summary>
#
# 1. Arabic billing is about a quarter of the sample; a twenty-point fall there moves the overall rate by about five
#    points, which week-to-week noise covers. Slices are where incidents live.
# 2. The drop alone fires on small samples by chance; the probability alone fires on tiny but real changes in large
#    slices. Together they alert on drops that are both large and unlikely to be noise.
# 3. It was right when it was written. Facts in a suite have editions; a tariff change must trigger a review of every
#    case that mentions the tariff, which is the source-freshness signal in the plan.
#
# </details>
#
# **Carry forward.** The capstone's monitoring plan needs owners, thresholds and regression cases with provenance.
