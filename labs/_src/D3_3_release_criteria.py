# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.3 · Release criteria for Fariz
#
# Day 3 · Session 3 (Writing release criteria) · 25 min.
#
# The vendor offers Fariz version 5. It scores higher than version 4 overall. The complaints operations lead wants it next week.
# Before anyone looks at the results, you write the criteria it must meet: what blocks a release, what only advises,
# and by how much it may be worse and still ship. Then you apply them.
#
# **Reference state.** `data/fariz/predictions_v4_v5.csv`: both versions' predictions on the 377 golden complaints
# that did not leak into training (Lab 1.4), and `data/fariz/operations.json` (latency and cost). Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · What Fariz must not get worse at (4')
# - [ ] 2 · The criteria file (7')
# - [ ] 3 · Paired intervals for each check (6')
# - [ ] 4 · The verdict, check by check (5')
# - [ ] 5 · The note to the system owner (3')
# - [ ] ✱ Stretch · The same criteria with a margin of zero
#
# AI policy: AI-tutor. The criteria are a decision you sign; write them yourself.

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

P = pd.read_csv(W.DATA / "fariz" / "predictions_v4_v5.csv")
OPS = W.read_json(W.DATA / "fariz" / "operations.json")
P["ok4"] = (P.v4 == P.label).astype(int)
P["ok5"] = (P.v5 == P.label).astype(int)
print(f"{len(P)} items; accuracy v4 {P.ok4.mean():.3f}, v5 {P.ok5.mean():.3f}")
print(P.label.value_counts().to_string())

# %% [markdown]
# ## 1 · What Fariz must not get worse at (4')
#
# Version 5 is better on average. Averages hide the class that matters most: a leak or safety complaint routed
# anywhere but the emergency desk waits up to two days. Write down, before computing anything, which checks block
# and which only advise. The criteria are fixed before the results: criteria written after seeing them are chosen to
# pass.
#
# | Check | Kind | Rule |
# |---|---|---|
# | Accuracy, all items | blocking | non-inferior to v4 with a margin |
# | Accuracy, Arabic items | blocking | non-inferior to v4 with a margin |
# | Recall of `leak_safety` | blocking | a floor that does not depend on v4 |
# | Macro-F1 | advisory | not lower than v4 |
# | p95 latency, cost | advisory | ceilings from the operations team |
#
# ## 2 · The criteria file (7')
#
# ✏️ **Exercise** · `criteria()` returns the criteria as data: an id, a metric, a slice, a rule (`non_inferior`,
# `floor`, `max`, `not_lower`) and its number. A non-inferiority check passes when the **lower bound** of the 95%
# paired interval of v5 minus v4 is above minus the margin.

# %%
def criteria() -> dict:
    # BEGIN SOLUTION
    return {"system": "Fariz", "version": "criteria-fariz-v1", "fixed_on": "2026-11-01", "owner": "Complaints operations lead",
            "blocking": [
                {"id": "B1", "metric": "accuracy", "slice": "all", "rule": "non_inferior", "margin": 0.02},
                {"id": "B2", "metric": "accuracy", "slice": "ar", "rule": "non_inferior", "margin": 0.03},
                {"id": "B3", "metric": "recall", "slice": "leak_safety", "rule": "floor", "value": 0.95}],
            "advisory": [
                {"id": "A1", "metric": "macro_f1", "slice": "all", "rule": "not_lower"},
                {"id": "A2", "metric": "p95_latency_ms", "slice": "all", "rule": "max", "value": 800},
                {"id": "A3", "metric": "cost_sar_per_1000", "slice": "all", "rule": "max", "value": 1.20}]}
    # END SOLUTION


# %%
try:
    C = criteria()
except NotImplementedError:
    C = {"blocking": [{"id": "B1", "metric": "accuracy", "slice": "all", "rule": "non_inferior", "margin": 0.02},
                      {"id": "B2", "metric": "accuracy", "slice": "ar", "rule": "non_inferior", "margin": 0.03},
                      {"id": "B3", "metric": "recall", "slice": "leak_safety", "rule": "floor", "value": 0.95}],
         "advisory": [{"id": "A1", "metric": "macro_f1", "slice": "all", "rule": "not_lower"},
                      {"id": "A2", "metric": "p95_latency_ms", "slice": "all", "rule": "max", "value": 800},
                      {"id": "A3", "metric": "cost_sar_per_1000", "slice": "all", "rule": "max", "value": 1.20}]}
    print("(safety net: the office's criteria)")
W.check(any(c["rule"] == "floor" for c in C["blocking"]), "a blocking floor for the class that matters most")
W.write_json(W.artifacts("lab-3-3") / "fariz_criteria.json", C)

# %% [markdown]
# ## 3 · Paired intervals (6')
#
# Both versions classified the same items, so each item gives a paired difference in correctness. Complaints are
# independent here (one per customer), so resample items: `W.paired_cluster_ci(diff, clusters)` with each item as
# its own cluster.
#
# ✏️ **Exercise** · `measure()` returns a dict of everything the checks read: the paired difference and interval
# of accuracy overall and in Arabic, v5's leak and safety recall, both macro-F1 scores, and the operations figures.

# %%
def macro_f1(y, p) -> float:
    f = []
    for c in sorted(set(y)):
        tp = ((p == c) & (y == c)).sum()
        prec = tp / max(1, (p == c).sum())
        rec = tp / max(1, (y == c).sum())
        f.append(0 if tp == 0 else 2 * prec * rec / (prec + rec))
    return float(np.mean(f))


def measure() -> dict:
    # BEGIN SOLUTION
    d = P.ok5 - P.ok4
    ar = P.language == "ar"
    leak = P.label == "leak_safety"
    return {"accuracy|all": W.paired_cluster_ci(d, P.id), "accuracy|ar": W.paired_cluster_ci(d[ar], P.id[ar]),
            "recall|leak_safety": float(P.ok5[leak].mean()), "recall_v4|leak_safety": float(P.ok4[leak].mean()),
            "macro_f1|v4": macro_f1(P.label, P.v4), "macro_f1|v5": macro_f1(P.label, P.v5),
            "p95_latency_ms": OPS["v5"]["p95_latency_ms"], "cost_sar_per_1000": OPS["v5"]["cost_sar_per_1000"]}
    # END SOLUTION


# %%
try:
    M = measure()
except NotImplementedError:
    ref = W.reference("fariz")
    M = {"accuracy|all": (ref["acc_v5"] - ref["acc_v4"], np.nan, np.nan),
         "accuracy|ar": (ref["acc_ar_v5"] - ref["acc_ar_v4"], np.nan, np.nan),
         "recall|leak_safety": ref["leak_recall_v5"], "recall_v4|leak_safety": ref["leak_recall_v4"]}
for k, v in M.items():
    print(f"{k:24s} {v if not isinstance(v, tuple) else tuple(round(x, 4) for x in v)}")

# %% [markdown]
# ## 4 · The verdict, check by check (5')
#
# ✏️ **Exercise** · `evaluate(C, M)` returns one row per check: `id`, `kind`, `value`, `passed`, and a `reason`
# written for a person. The release passes when every blocking check passes.

# %%
def evaluate(C: dict, M: dict) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for kind in ("blocking", "advisory"):
        for c in C[kind]:
            if c["rule"] == "non_inferior":
                est, lo, hi = M[f"{c['metric']}|{c['slice']}"]
                ok = lo > -c["margin"]
                why = f"v5 - v4 = {est:+.3f}, 95% ({lo:+.3f}, {hi:+.3f}); lower bound vs -{c['margin']}"
                val = lo
            elif c["rule"] == "floor":
                val = M[f"{c['metric']}|{c['slice']}"]
                ok = val >= c["value"]
                why = f"v5 recall {val:.3f} (v4 {M['recall_v4|' + c['slice']]:.3f}) vs floor {c['value']}"
            elif c["rule"] == "not_lower":
                val = M["macro_f1|v5"]
                ok = val >= M["macro_f1|v4"]
                why = f"macro-F1 {val:.3f} vs v4 {M['macro_f1|v4']:.3f}"
            else:
                val = M[c["metric"]]
                ok = val <= c["value"]
                why = f"{val} vs ceiling {c['value']}"
            rows.append({"id": c["id"], "kind": kind, "value": round(float(val), 4), "passed": bool(ok), "reason": why})
    return pd.DataFrame(rows)
    # END SOLUTION


# %%
try:
    V = evaluate(C, M)
    print(V.to_string(index=False))
    released = bool(V[V.kind == "blocking"].passed.all())
    print("\nVERDICT:", "release" if released else "blocked")
    W.check(not released and V.set_index("id").loc["B3", "passed"] == False, "v5 is blocked by the leak floor")
    W.check(V.set_index("id").loc["B1", "passed"], "v5 is non-inferior overall")
except NotImplementedError:
    print("(evaluate is not written yet) Expected: B1 and B2 pass, B3 fails at 0.887 against 0.95: blocked.")

# %% [markdown]
# ## 5 · The note to the system owner (3')
#
# Write three sentences to the complaints operations lead: the verdict, the one check that blocked it and by how much, and what the vendor
# would need to show for a re-submission. Put no number in it that the table above does not hold.

# %%
def note() -> str:
    # BEGIN SOLUTION
    b3 = V.set_index("id").loc["B3"]
    return (f"Fariz v5 is blocked: it is no worse than v4 overall or in Arabic, but its recall of leak and safety "
            f"complaints is {b3.value:.1%}, below the 95% floor (v4: {M['recall_v4|leak_safety']:.1%}). "
            f"The extra misses are Arabic leak reports routed to the meter queue. A re-submission needs leak and "
            f"safety recall of at least 95% on the same 377 items, with the blocking checks re-run unchanged.")
    # END SOLUTION


# %%
try:
    print(note())
except (NotImplementedError, NameError):
    print("(the note is not written yet)")

# %% [markdown]
# ## ✱ Stretch · A margin of zero
#
# Set B1's margin to 0 (v5 must not be worse at all, at the lower bound). Does v5 still pass B1? What does a margin
# of zero demand of the sample size, given Day 2?

# %% [markdown]
# ## Check yourself
#
# 1. Why is B1 judged on the lower bound of the interval and not on the point estimate?
# 2. Why is the leak and safety check a floor rather than a non-inferiority check against v4?
# 3. The complaints operations lead says the vendor will fix leak recall "in the next patch". Can v5 ship now with an exception?
#
# <details><summary>Answers</summary>
#
# 1. Non-inferiority asks whether a meaningful loss can be ruled out. The point estimate can be above zero while the
#    data are still compatible with a loss larger than the margin.
# 2. A floor protects people whatever v4 did: if v4 had been poor, "no worse than v4" would still route leaks to the
#    wrong desk. For the class that carries safety, the bar is absolute.
# 3. Only through the exception process of Day 4: an expiry, an owner, a compensating control (for example a
#    keyword rule that sends every complaint mentioning a leak to the emergency desk), and the board's sign-off for a
#    Tier 1 system. "Next patch" is not an expiry.
#
# </details>
#
# **Carry forward.** Lab 3.4 back-tests a criteria file of this shape on eight past candidates of Rafid.
