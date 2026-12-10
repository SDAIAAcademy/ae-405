# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.1 · An inventory of four systems
#
# Day 1 · Session 1 (An inventory comes before a suite) · 25 min.
#
# A new head of the evaluation office has just been appointed at Wadi Noor Utilities. Before anyone writes a
# suite, he wants one row per AI system: who owns it, who it serves, how often it changes, and which evidence it
# lacks. Three exports describe the four systems, and they disagree. You reconcile them.
#
# **Reference state.** `data/inventory/`: the procurement register, the IT asset list, a team survey, the change
# log, the evidence register and the baseline every production system must meet. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the three exports (4')
# - [ ] 2 · One row per system: an alias table (7')
# - [ ] 3 · Owners, users, reach and change rate (5')
# - [ ] 4 · The evidence each system lacks (6')
# - [ ] 5 · The gap table for the head of the evaluation office (3')
# - [ ] ✱ Stretch · Estimate the evaluation load of a quarter
#
# AI policy: AI-tutor. An assistant may explain a pandas call; it does not write the reconciliation for you.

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

INV = W.DATA / "inventory"

# %% [markdown]
# ## 1 · The three exports (4')
#
# Procurement knows contracts, IT knows servers, the teams know what they use. Read all three before you trust any.

# %%
procurement = pd.read_csv(INV / "procurement_register.csv")
assets = pd.read_csv(INV / "it_asset_list.csv")
survey = W.read_json(INV / "team_survey.json")
print(procurement[["contract_id", "product_name", "business_owner"]].to_string(index=False))
print()
print(assets.to_string(index=False))
print()
for team in survey:
    for s in team["systems"]:
        print(f"{team['team']:22s} {s['name']:22s} owner: {s['owner']}")

# %% [markdown]
# **Look at** which names refer to the same system, which owner has left, and which system has no server in the IT
# list at all.
#
# ## 2 · One row per system (7')
#
# ✏️ **Exercise** · `make_aliases()` returns every name that appears in the three exports, mapped to one of
# `Rafid`, `Fariz`, `Raqeeb`, `Bannaa`. `canonical(name)` then raises `KeyError` for a name nobody mapped: a new
# name is a question for its owner, not a guess.

# %%
NAMES = sorted(set(procurement["product_name"]) | set(assets["service_name"]) |
               {s["name"] for t in survey for s in t["systems"]})
print(NAMES)


def make_aliases() -> dict[str, str]:
    # BEGIN SOLUTION
    return {
        "Rafid customer assistant": "Rafid", "RAFID-WEB": "Rafid", "Rafid": "Rafid",
        "Complaint Router v2": "Fariz", "FARIZ-PROD": "Fariz", "the complaint router": "Fariz",
        "Meter anomaly scoring": "Raqeeb", "RAQEEB-BATCH": "Raqeeb", "Raqeeb": "Raqeeb",
        "Developer tools API subscription": "Bannaa", "Bannaa": "Bannaa",
    }
    # END SOLUTION


# %%
# Check, with a safety net: the cells below still run when the exercise is not done yet
try:
    ALIASES = make_aliases()
except NotImplementedError:
    ALIASES = W.reference("aliases")


def canonical(name: str) -> str:
    return ALIASES[name]


systems = sorted({canonical(n) for n in NAMES})
W.check(systems == ["Bannaa", "Fariz", "Rafid", "Raqeeb"], "four systems, one name each")
in_assets = {canonical(n) for n in assets["service_name"]}
print("No server in the IT asset list:", sorted(set(systems) - in_assets))

# %% [markdown]
# ## 3 · Owners, users, reach and change rate (5')
#
# ✏️ **Exercise** · Build `inventory`, one row per system with `owner` (the current owner, from the survey),
# `users`, `reach_per_month`, `changes_90d` (changes in the 90 days to 2026-11-01, from the change log) and
# `last_change`.

# %%
changes = pd.read_csv(INV / "change_log.csv", parse_dates=["date"])
TODAY = pd.Timestamp("2026-11-01")


def build_inventory() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for team in survey:
        for s in team["systems"]:
            name = canonical(s["name"])
            c = changes[changes["system"] == name]
            rows.append({"system": name, "owner": s["owner"].split(" (")[0], "users": s["users"],
                         "reach_per_month": s["reach_per_month"],
                         "changes_90d": int((c["date"] >= TODAY - pd.Timedelta(days=90)).sum()),
                         "last_change": c["date"].max().strftime("%Y-%m-%d")})
    return pd.DataFrame(rows).set_index("system").loc[["Rafid", "Fariz", "Raqeeb", "Bannaa"]]
    # END SOLUTION


# %%
try:
    inventory = build_inventory()
except NotImplementedError:
    inventory = pd.DataFrame(W.reference("inventory")).set_index("system").drop(columns="lacks")
print(inventory.to_string())
W.check(inventory.loc["Raqeeb", "owner"] == "Metering analytics lead", "Raqeeb's current owner, not the one who left")
W.check(inventory.loc["Bannaa", "changes_90d"] == 11, "Bannaa changed 11 times in 90 days")

# %% [markdown]
# ## 4 · The evidence each system lacks (6')
#
# ✏️ **Exercise** · `lacks(system)` returns the sorted list of baseline items the system does not meet:
# `capability`, `regression` (none on or after the last change), `subgroup` (only for a system that reads or writes
# Arabic and English, and only when the evidence register shows both languages), `monitoring`. An owner is checked in
# step 3.

# %%
evidence = pd.read_csv(INV / "evidence_register.csv", parse_dates=["last_run"])
baseline = W.read_json(INV / "baseline.json")
LANGS = {canonical(s["name"]): s["languages"] for t in survey for s in t["systems"]}
print(evidence.to_string(index=False))


def lacks(system: str) -> list[str]:
    # BEGIN SOLUTION
    ev = evidence[evidence["system"] == system]
    have = set(ev["evidence"])
    out = []
    if "capability" not in have:
        out.append("capability")
    last = pd.Timestamp(inventory.loc[system, "last_change"])
    reg = ev[ev["evidence"] == "regression"]
    if reg.empty or reg["last_run"].max() < last:
        out.append("regression")
    if len(LANGS[system]) > 1:
        sub = ev[ev["evidence"] == "subgroup"]
        if sub.empty or sub["note"].str.contains("only").any():
            out.append("subgroup")
    if "monitoring" not in have:
        out.append("monitoring")
    return sorted(out)
    # END SOLUTION


# %%
expected = {r["system"]: r["lacks"] for r in W.read_json(W.DATA / "reference" / "inventory.json")}
try:
    gaps = {s: lacks(s) for s in inventory.index}
except NotImplementedError:
    gaps = W.reference("inventory")
    gaps = {r["system"]: r["lacks"] for r in gaps}
for s, g in gaps.items():
    print(f"{s:8s} lacks {g}")
W.check(gaps == expected, "the gaps match the evaluation office's reading")

# %% [markdown]
# ## 5 · The gap table (3')
#
# One table the head of the evaluation office can take to the release board: a row per system, a column per baseline item, a mark where evidence
# is missing. Save it; the board's first question will be "who fixes which gap by when".

# %%
table = pd.DataFrame({item: ["missing" if item in gaps[s] else "" for s in inventory.index]
                      for item in ["capability", "regression", "subgroup", "monitoring"]}, index=inventory.index)
table.insert(0, "owner", inventory["owner"])
table.insert(1, "changes_90d", inventory["changes_90d"])
print(table.to_string())
out = W.artifacts("lab-1-1") / "gap_table.csv"
table.to_csv(out)
print("saved", out.relative_to(W.LABS))

# %% [markdown]
# ## ✱ Stretch · The evaluation load of a quarter
#
# If every change triggers one regression run, and a regression run costs about half a day of an analyst's time
# for review, how many analyst days does each system need in a quarter at its current change rate? Which system
# would you ask to batch its changes?

# %%
print((inventory["changes_90d"] * 0.5).rename("analyst_days_per_quarter").to_string())

# %% [markdown]
# ## Check yourself
#
# 1. Why is Bannaa missing from the IT asset list, and why does that matter for an evaluation programme?
# 2. Raqeeb has a regression set. Why does it still lack regression evidence?
# 3. Rafid passes every baseline item but one. Which, and why is it the one an Arabic-speaking customer would notice?
#
# <details><summary>Answers</summary>
#
# 1. It runs on a developer API subscription, not on a server IT manages, so an inventory built from servers misses
#    it. A system nobody lists is a system nobody evaluates, and it changed eleven times in 90 days.
# 2. Its last regression run is from June; it has been retrained three times since. Evidence older than the last
#    change says nothing about the system in production.
# 3. Subgroup slices: Rafid's results are reported for English only, and more than half its users write in Arabic.
#
# </details>
#
# **Carry forward.** Lab 1.3 uses the same four gaps from the supplied reference, not from this notebook.
