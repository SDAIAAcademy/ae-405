# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.2 · Twelve systems, one matrix
#
# Day 1 · Session 2 (Tiering by impact, autonomy and reach) · 25 min.
#
# Wadi Noor runs twelve AI systems. You rate each one with the likelihood and impact scales of the National AI Risk
# Management Framework (four levels each; the risk level is their product), apply the evaluation office's tier rule,
# compare with a neighbour's ratings and settle two disagreements in writing.
#
# **Reference state.** `data/tiering/systems12.json` (descriptions) and `data/tiering/neighbour_scores.json`.
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the twelve descriptions (5')
# - [ ] 2 · Rate likelihood and impact (8')
# - [ ] 3 · The tier rule: level, band, then autonomy and reach (4')
# - [ ] 4 · Compare with a neighbour (4')
# - [ ] 5 · Two disagreements resolved in writing (4')
# - [ ] ✱ Stretch · Move the reach threshold and see who changes tier
#
# AI policy: AI-tutor. An assistant may explain the scales; your ratings and resolutions are your own.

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

import textwrap
import pandas as pd
import wadi as W

SYSTEMS = W.read_json(W.DATA / "tiering" / "systems12.json")
NEIGHBOUR = W.read_json(W.DATA / "tiering" / "neighbour_scores.json")

# %% [markdown]
# ## 1 · The twelve descriptions (5')
#
# The scales, in the course's words (the framework's text is the reference):
#
# | Likelihood | | Impact | |
# |---|---|---|---|
# | 1 rare | very unlikely to happen | 1 low | limited, local, quickly contained |
# | 2 unlikely | possible, not expected in normal use | 2 medium | noticeable, limited in scope, containable |
# | 3 likely | a real possibility given the system and its use | 3 high | significant, needs an organisational response |
# | 4 almost certain | expected unless effective controls exist | 4 catastrophic | severe, wide, possibly irreversible |
#
# Likelihood rises with exposure, ease and precedents, and falls with strong preventive controls. Impact rises with
# severity, scale and the sensitivity of the data or decision, and with slow recovery.

# %%
for s in SYSTEMS:
    print(f"{s['id']} {s['name']}  [{s['autonomy']}, {s['reach_per_month']:,} a month]")
    print(textwrap.indent(textwrap.fill(s["description"], 110), "    "))

# %% [markdown]
# ## 2 · Your ratings (8')
#
# ✏️ **Exercise** · `my_ratings()` returns `{"S01": (likelihood, impact), ...}` for all twelve. Write the fact that
# decided each rating in a comment: tomorrow a second reviewer reads your reasons, not your numbers.

# %%
def my_ratings() -> dict[str, tuple[int, int]]:
    # BEGIN SOLUTION
    return {
        "S01": (3, 3),  # answers go out unreviewed to 180,000 a month; wrong tariff answers have happened
        "S02": (2, 3),  # a misrouted leak waits two days: significant harm
        "S03": (2, 3),  # a wrong flag holds a bill; review within a day lowers likelihood, not impact
        "S04": (3, 2),  # changes often and writes code; every pull request reviewed
        "S05": (2, 2),  # staff edit every notice
        "S06": (2, 1),  # internal, no customer data
        "S07": (3, 3),  # health data; reviewers approve 92% within a minute, so review is weak control; precedents
        "S08": (2, 4),  # a wrong schedule can leave a district without water pressure
        "S09": (2, 1),  # every invoice posted by hand
        "S10": (3, 1),  # three precedents last year and unannounced vendor changes; impact limited to reviews
        "S11": (2, 2),  # dispatchers can reorder
        "S12": (2, 3),  # employment decisions with personal data
    }
    # END SOLUTION


# %%
try:
    MINE = my_ratings()
except NotImplementedError:
    MINE = {k: (v["likelihood"], v["impact"]) for k, v in W.reference("tiering").items()}
W.check(len(MINE) == 12 and all(1 <= l <= 4 and 1 <= i <= 4 for l, i in MINE.values()), "twelve ratings on 1 to 4")

# %% [markdown]
# ## 3 · The tier rule (4')
#
# ✏️ **Exercise** · `tier(likelihood, impact, autonomy, reach)`:
# 1. level = likelihood x impact; band by the framework: 1 to 2 low, 3 to 6 medium, 8 to 12 high, 16 catastrophic;
# 2. high or catastrophic is Tier 1, medium Tier 2, low Tier 3;
# 3. the evaluation office's rule (not the framework's): a system that acts alone and reaches 10,000 or more people a
#    month moves up one tier.

# %%
def band(level: int) -> str:
    # BEGIN SOLUTION
    return "low" if level <= 2 else "medium" if level <= 6 else "high" if level <= 12 else "catastrophic"
    # END SOLUTION


def tier(likelihood: int, impact: int, autonomy: str, reach: int) -> int:
    # BEGIN SOLUTION
    b = band(likelihood * impact)
    t = 1 if b in ("high", "catastrophic") else 2 if b == "medium" else 3
    if autonomy == "acts_alone" and reach >= 10000 and t > 1:
        t -= 1
    return t
    # END SOLUTION


# %%
REF = W.read_json(W.DATA / "reference" / "tiering.json")
by_id = {s["id"]: s for s in SYSTEMS}
try:
    W.check(all(tier(v["likelihood"], v["impact"], by_id[k]["autonomy"], by_id[k]["reach_per_month"]) == v["tier"]
                for k, v in REF.items()), "your rule gives the office's tiers on the office's ratings")
    tier_fn = tier
except NotImplementedError:
    print("(safety net: the tier rule is not written yet; using the office's tiers)")
    tier_fn = None

rows = []
for s in SYSTEMS:
    l, i = MINE[s["id"]]
    t = tier_fn(l, i, s["autonomy"], s["reach_per_month"]) if tier_fn else REF[s["id"]]["tier"]
    rows.append({"id": s["id"], "name": s["name"], "L": l, "I": i, "level": l * i, "tier": t})
mine = pd.DataFrame(rows).set_index("id")
print(mine.to_string())

# %% [markdown]
# ## 4 · Compare with a neighbour (4')
#
# Your neighbour rated the same twelve. Agreement on the tier is what matters for evidence; agreement on the
# numbers tells you whether you read the descriptions the same way.

# %%
nb = pd.DataFrame([{"id": k, "nL": v["likelihood"], "nI": v["impact"]} for k, v in NEIGHBOUR.items()]).set_index("id")
cmp_ = mine.join(nb)
cmp_["n_tier"] = [(tier_fn(r.nL, r.nI, by_id[k]["autonomy"], by_id[k]["reach_per_month"]) if tier_fn
                   else REF[k]["tier"]) for k, r in cmp_.iterrows()]
diff = cmp_[(cmp_.L != cmp_.nL) | (cmp_.I != cmp_.nI)]
print(diff[["name", "L", "I", "tier", "nL", "nI", "n_tier"]].to_string())
print(f"tier agreement: {(cmp_.tier == cmp_.n_tier).sum()} of 12")

# %% [markdown]
# ## 5 · Two disagreements resolved in writing (4')
#
# ✏️ **Exercise** · `resolutions()` returns one record per disagreement: `system`, `mine` and `neighbour` as
# `(L, I)`, `deciding_fact` (words quoted from the description that settle it) and `agreed` `(L, I)`. A resolution
# that quotes no fact is an opinion.

# %%
def resolutions() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"system": "S07", "mine": (3, 3), "neighbour": (3, 2), "agreed": (3, 3),
         "deciding_fact": "Health data",
         "note": "the officer's review is fast approval of 92%, so it does not lower impact; health data raises it"},
        {"system": "S10", "mine": (3, 1), "neighbour": (2, 1), "agreed": (3, 1),
         "deciding_fact": "the vendor changes the model without notice",
         "note": "three precedents last year and no control over changes make it likely"}]
    # END SOLUTION


# %%
try:
    RES = resolutions()
except NotImplementedError:
    RES = []
    print("(no resolutions written yet)")
for r in RES:
    W.check(r["deciding_fact"].lower() in by_id[r["system"]]["description"].lower(),
            f"{r['system']}: the deciding fact is quoted from the description")
W.check({r["system"] for r in RES} == set(diff.index) or not RES, "one resolution per disagreement")
W.write_json(W.artifacts("lab-1-2") / "tiering_register.json",
             {"ratings": {k: list(v) for k, v in MINE.items()}, "resolutions": RES})

# %% [markdown]
# ## ✱ Stretch · Move the reach threshold
#
# Set the threshold to 50,000. Which systems change tier? Is the threshold a risk judgement or a capacity one?

# %%
if tier_fn:
    for s in SYSTEMS:
        l, i = MINE[s["id"]]
        a, b = tier_fn(l, i, s["autonomy"], s["reach_per_month"]), None
        b = tier_fn(l, i, s["autonomy"], s["reach_per_month"] if s["reach_per_month"] >= 50000 else 0)
        if a != b:
            print(s["id"], s["name"], a, "->", b)

# %% [markdown]
# ## Check yourself
#
# 1. Fariz is "medium" on the national matrix but Tier 1 here. Which rule did that, and is it the framework's?
# 2. A case officer approves every S07 decision. Why does that not lower its impact?
# 3. With your neighbour's rating, S07 would be Tier 2. What would that remove from its evidence?
#
# <details><summary>Answers</summary>
#
# 1. The office's autonomy and reach rule: it acts alone on 25,000 complaints a month. The framework sets the level
#    and the band; the step up is Wadi Noor's own rule, and the tiering rationale must say so.
# 2. Review changes how likely a wrong decision is to take effect, not how bad it is when it does; and a review that
#    approves 92% within a minute is weak control, so it barely lowers likelihood either.
# 3. Human review before and after release, which the evidence matrix of Lab 1.3 requires for Tier 1 only: a system
#    that reads medical certificates would ship on automated checks alone. One misread fact moves a whole tier.
#
# </details>
#
# **Carry forward.** Lab 1.3 starts from the office's ratings in `data/reference/tiering.json`.
