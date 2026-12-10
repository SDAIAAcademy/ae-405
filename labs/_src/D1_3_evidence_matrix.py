# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.3 · An evidence matrix a second reviewer can apply
#
# Day 1 · Session 3 (The evidence each tier needs) · 25 min.
#
# A tier is only useful if it says what evidence a system needs before release and after it. You write Wadi Noor's
# evidence matrix for three tiers, check it against four rules, apply it to the four systems, and then to two new
# systems that a second reviewer has already classified. If your matrix and theirs disagree, the matrix is not yet
# a rule anyone else can apply.
#
# **Reference state.** The office's tiers (`data/reference/tiering.json`), the evidence register
# (`data/inventory/evidence_register.csv`), two new systems and the second reviewer's reading
# (`data/tiering/new_systems.json`, `second_reviewer.json`). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Evidence types and the two phases (3')
# - [ ] 2 · Write the matrix for three tiers (8')
# - [ ] 3 · Validate it against four rules (5')
# - [ ] 4 · Apply it to the four systems (5')
# - [ ] 5 · Two new systems against a second reviewer (4')
# - [ ] ✱ Stretch · Minimum sizes that grow with the tier
#
# AI policy: AI-tutor. The matrix is a policy you will defend; write it yourself.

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

TIERS = W.read_json(W.DATA / "reference" / "tiering.json")
EVIDENCE = pd.read_csv(W.DATA / "inventory" / "evidence_register.csv")
NEW = W.read_json(W.DATA / "tiering" / "new_systems.json")
SECOND = W.read_json(W.DATA / "tiering" / "second_reviewer.json")

# %% [markdown]
# ## 1 · Evidence types and phases (3')
#
# | Evidence | Before release | After release |
# |---|---|---|
# | `capability` | does it do the task, on a frozen golden set | periodic re-run |
# | `regression` | nothing that worked before broke | on every change |
# | `adversarial` | misuse, injection, unsafe requests | new attacks from incidents |
# | `subgroup` | results by language and customer group | the same slices in monitoring |
# | `human_review` | people grade a sample the graders cannot | a sampled review queue |
# | `monitoring` | (not applicable) | a production signal with an owner |
#
# Each cell of the matrix is `required`, `advisory` or `none`.

# %%
EVIDENCE_TYPES = ["capability", "regression", "adversarial", "subgroup", "human_review", "monitoring"]
PHASES = ["before", "after"]

# %% [markdown]
# ## 2 · The matrix (8')
#
# ✏️ **Exercise** · `matrix()` returns `{tier: {evidence: {"before": ..., "after": ...}}}` for tiers 1, 2, 3, and a key
# `"min_items"` with the smallest capability set per tier. The four rules of step 3 say what a defensible matrix
# must satisfy; decide everything else yourself.

# %%
def matrix() -> dict:
    # BEGIN SOLUTION
    R, A, N = "required", "advisory", "none"
    t3 = {"capability": {"before": R, "after": A}, "regression": {"before": R, "after": R},
          "adversarial": {"before": N, "after": N}, "subgroup": {"before": R, "after": A},
          "human_review": {"before": N, "after": N}, "monitoring": {"before": N, "after": A}}
    t2 = {**t3, "adversarial": {"before": R, "after": A}, "monitoring": {"before": N, "after": R},
          "capability": {"before": R, "after": R}}
    t1 = {**t2, "human_review": {"before": R, "after": R}, "subgroup": {"before": R, "after": R},
          "adversarial": {"before": R, "after": R}}
    return {1: t1, 2: t2, 3: t3, "min_items": {1: 400, 2: 200, 3: 100}}
    # END SOLUTION


# %%
try:
    M = matrix()
except NotImplementedError:
    M = {int(k) if k.isdigit() else k: v for k, v in W.reference("evidence_matrix").items()}
    M["min_items"] = {int(k): v for k, v in M["min_items"].items()}
print(pd.DataFrame({f"T{t} {ph}": {e: M[t][e][ph] for e in EVIDENCE_TYPES} for t in (1, 2, 3) for ph in PHASES})
      .to_string())

# %% [markdown]
# ## 3 · Four rules (5')
#
# ✏️ **Exercise** · `violations(M)` returns a list of strings, one per broken rule:
# 1. **monotone**: whatever a tier requires, every higher tier (lower number) requires too;
# 2. **human review**: Tier 1 requires it before and after release;
# 3. **slices**: every tier requires subgroup results before release (Arabic and English, customer groups);
# 4. **sizes**: `min_items` never falls as the tier rises.

# %%
ORDER = {"none": 0, "advisory": 1, "required": 2}


def violations(m: dict) -> list[str]:
    # BEGIN SOLUTION
    out = []
    for e in EVIDENCE_TYPES:
        for ph in PHASES:
            for hi, lo in ((1, 2), (2, 3)):
                if ORDER[m[hi][e][ph]] < ORDER[m[lo][e][ph]]:
                    out.append(f"monotone: T{hi} {e} {ph} is weaker than T{lo}")
    if not (m[1]["human_review"]["before"] == m[1]["human_review"]["after"] == "required"):
        out.append("human review: Tier 1 must require it before and after")
    for t in (1, 2, 3):
        if m[t]["subgroup"]["before"] != "required":
            out.append(f"slices: T{t} must require subgroup results before release")
    mi = m["min_items"]
    if not (mi[1] >= mi[2] >= mi[3]):
        out.append("sizes: min_items must not fall as the tier rises")
    return out
    # END SOLUTION


# %%
broken = {**{t: {e: dict(v) for e, v in M[t].items()} for t in (1, 2, 3)}, "min_items": {1: 50, 2: 200, 3: 100}}
broken[1]["human_review"]["after"] = "advisory"
try:
    W.check(violations(M) == [], "your matrix keeps the four rules")
    W.check(len(violations(broken)) == 2, "a matrix with two faults is caught twice")
except NotImplementedError:
    print("(the validator is not written yet)")

# %% [markdown]
# ## 4 · Apply it to the four systems (5')
#
# ✏️ **Exercise** · `required_before(tier, languages)` returns the sorted evidence a system must have before its
# next release. Subgroup slices by language apply only to a system that serves two languages.

# %%
def required_before(tier: int, languages: list[str]) -> list[str]:
    # BEGIN SOLUTION
    req = [e for e in EVIDENCE_TYPES if M[tier][e]["before"] == "required"]
    if len(languages) < 2:
        req = [e for e in req if e != "subgroup"]
    return sorted(req)
    # END SOLUTION


# %%
FOUR = {"Rafid": ("S01", ["ar", "en"]), "Fariz": ("S02", ["ar", "en"]), "Raqeeb": ("S03", []), "Bannaa": ("S04", [])}
have = {s: set(EVIDENCE[(EVIDENCE.system == s) & ~EVIDENCE.note.str.contains("only", na=False)].evidence) for s in FOUR}
try:
    for name, (sid, langs) in FOUR.items():
        t = TIERS[sid]["tier"]
        need = required_before(t, langs)
        print(f"{name:7s} Tier {t}  needs {need}\n         missing {sorted(set(need) - have[name])}")
    W.check("human_review" in set(required_before(1, ["ar", "en"])) - have["Rafid"], "Rafid lacks human review")
except NotImplementedError:
    print("(required_before is not written yet)")

# %% [markdown]
# ## 5 · Two new systems and a second reviewer (4')
#
# The second reviewer tiered S13 and S14 with the same rules and wrote the evidence each needs before release. Apply
# yours. Two reviewers who reach the same result from the same rules: that is the evidence for outcome LO2.

# %%
def tier_of(s):
    level = s["likelihood"] * s["impact"]
    t = 1 if level >= 8 else 2 if level >= 3 else 3
    if s["autonomy"] == "acts_alone" and s["reach_per_month"] >= 10000 and t > 1:
        t -= 1
    return t


try:
    for s in NEW:
        mine = {"tier": tier_of(s), "before": required_before(tier_of(s), s["languages"])}
        print(s["id"], s["name"], "mine:", mine, "\n    second reviewer:", SECOND[s["id"]])
        W.check(mine == SECOND[s["id"]], f"{s['id']}: the same result as the second reviewer")
    W.write_json(W.artifacts("lab-1-3") / "evidence_matrix.json", {str(k): v for k, v in M.items()})
except NotImplementedError:
    print("(required_before is not written yet)")

# %% [markdown]
# ## ✱ Stretch · Sizes that grow with the tier
#
# Your `min_items` says how large a capability set must be. Day 2 shows how to size it from the effect you need to
# detect. For now: with 400 items and a pass rate near 80%, what is the half-width of a naive 95% interval?

# %%
p, n = 0.8, M["min_items"][1]
print(f"half-width at n={n}: {1.96 * (p * (1 - p) / n) ** 0.5:.3f}")

# %% [markdown]
# ## Check yourself
#
# 1. Why does Tier 3 still require subgroup slices before release?
# 2. Your matrix says Tier 2 needs monitoring after release but not before. What does "monitoring before release"
#    even mean, and why is the cell `none`?
# 3. The second reviewer gave S13 Tier 1 although its level is 9 and it would be Tier 1 anyway. When does the
#    autonomy and reach rule change S13's tier?
#
# <details><summary>Answers</summary>
#
# 1. The course's responsible-use rule: every result is sliced by language and customer group. A low-risk system can
#    still fail Arabic speakers, and a slice costs little when the set already holds both languages.
# 2. Monitoring is a production signal; before release there is no production. The pre-release equivalent is the
#    monitoring plan, which the change review checks (Day 4).
# 3. Never: the rule moves a system up one tier and Tier 1 is the top. It would matter if S13 were rated level 6.
#
# </details>
#
# **Carry forward.** The capstone's tiering section is this matrix applied to your own system.
