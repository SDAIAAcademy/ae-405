# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.4 · Two golden sets in the registry
#
# Day 1 · Session 4 (A shared harness and dataset registry) · 25 min.
#
# The platform engineer runs the shared harness. From next month a suite runs only on a dataset that has a registry
# record: a version anyone can recompute, an owner, a licence, a language mix and a leakage check. You register
# Fariz's complaint set and Rafid's question set. Both have a problem the record must show.
#
# **Reference state.** `data/registry/`: `fariz_golden_v2.jsonl` (400 labelled complaints),
# `fariz_train.jsonl` (3,000 training complaints), `rafid_golden_v3.jsonl` (300 questions) and Rafid's system
# prompt. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · What a registry record holds (3')
# - [ ] 2 · A version from the content, and the language mix (5')
# - [ ] 3 · Leakage into the training data (7')
# - [ ] 4 · Leakage into the prompt (4')
# - [ ] 5 · Two records, validated (6')
# - [ ] ✱ Stretch · A record for the grader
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

import json
from collections import Counter
import wadi as W

REG = W.DATA / "registry"
FARIZ = W.read_jsonl(REG / "fariz_golden_v2.jsonl")
TRAIN = W.read_jsonl(REG / "fariz_train.jsonl")
RAFID = W.read_jsonl(REG / "rafid_golden_v3.jsonl")
PROMPT = (REG / "rafid_system_prompt.md").read_text(encoding="utf-8")
print(len(FARIZ), len(TRAIN), len(RAFID))
print(FARIZ[0], RAFID[0], sep="\n")

# %% [markdown]
# ## 1 · A registry record (3')
#
# | Field | Why the programme needs it |
# |---|---|
# | `name`, `version` | a result names the exact set it ran on; the version is a hash of the content, so anyone can recompute it |
# | `owner` | the person who answers for its labels and retires it |
# | `licence` | whether it may be used, shared, published in a capstone |
# | `items`, `language_mix` | what a result on it can and cannot say about Arabic users |
# | `leakage` | where its items might already be: training data, prompts, examples |
# | `status` | `approved` or `blocked`, with the reason |

# %%
REQUIRED = ["name", "version", "owner", "licence", "items", "language_mix", "leakage", "status"]

# %% [markdown]
# ## 2 · Version and language mix (5')
#
# ✏️ **Exercise** · `content_version(rows)`: the first 12 hex digits of SHA-256 over the rows serialised as JSON lines,
# **sorted by id**, with sorted keys, so that the order of the file does not change the version. `language_mix(rows)`:
# the share of each language, rounded to 4 places.

# %%
def content_version(rows: list[dict]) -> str:
    # BEGIN SOLUTION
    lines = [json.dumps(r, ensure_ascii=False, sort_keys=True) for r in sorted(rows, key=lambda r: r["id"])]
    return W.sha12("\n".join(lines))
    # END SOLUTION


def language_mix(rows: list[dict]) -> dict[str, float]:
    # BEGIN SOLUTION
    c = Counter(r["language"] for r in rows)
    return {k: round(v / len(rows), 4) for k, v in sorted(c.items())}
    # END SOLUTION


# %%
try:
    v1 = content_version(FARIZ)
    W.check(v1 == content_version(list(reversed(FARIZ))), "the version does not depend on the order of the file")
    W.check(v1 != content_version(FARIZ[:-1]), "removing one item changes the version")
    mix = language_mix(FARIZ)
except NotImplementedError:
    v1, mix = "not-computed", W.reference("registry")["fariz_language_mix"]
print("Fariz golden v2:", v1, mix)

# %% [markdown]
# ## 3 · Leakage into the training data (7')
#
# A golden item that also sits in the training data measures memory, not skill. Exact matching misses copies that
# differ by punctuation, case, spacing or Arabic tatweel. `W.normalise(text)` removes those differences.
#
# ✏️ **Exercise** · `leaked(golden, train)` returns the sorted ids of golden items whose normalised text appears in
# the normalised training texts.

# %%
print(W.normalise("Water is leaking, FAST!!"), "|", W.normalise("تسرب  مـاء،"))


def leaked(golden: list[dict], train: list[dict]) -> list[str]:
    # BEGIN SOLUTION
    seen = {W.normalise(t["text"]) for t in train}
    return sorted(g["id"] for g in golden if W.normalise(g["text"]) in seen)
    # END SOLUTION


# %%
try:
    LEAKED = leaked(FARIZ, TRAIN)
except NotImplementedError:
    LEAKED = W.reference("registry")["fariz_leaked"]
exact = sorted(g["id"] for g in FARIZ if g["text"] in {t["text"] for t in TRAIN})
print(f"exact matches: {len(exact)}; after normalising: {len(LEAKED)}")
W.check(len(LEAKED) == 23, "23 golden complaints are in the training data")

# %% [markdown]
# ## 4 · Leakage into the prompt (4')
#
# Rafid's system prompt carries four worked examples. If they are golden questions, Rafid has seen the answers.
#
# ✏️ **Exercise** · `in_prompt(golden, prompt)` returns the sorted ids of golden questions that appear in the prompt.

# %%
def in_prompt(golden: list[dict], prompt: str) -> list[str]:
    # BEGIN SOLUTION
    p = W.normalise(prompt)
    return sorted(g["id"] for g in golden if W.normalise(g["question"]) in p)
    # END SOLUTION


# %%
try:
    SHOTS = in_prompt(RAFID, PROMPT)
except NotImplementedError:
    SHOTS = W.reference("registry")["rafid_in_prompt"]
print(SHOTS)
W.check(len(SHOTS) == 4, "four golden questions are worked examples in the prompt")

# %% [markdown]
# ## 5 · Two records, validated (6')
#
# ✏️ **Exercise** · `record_fariz()` and `record_rafid()` return registry records with every field of step 1.
# `validate(rec)` returns the list of problems: a missing field; an owner not in `W.ROSTER`; a licence that contains
# `unknown` while the status is `approved`; leakage hits while the status is `approved`.
# Look at the `provenance` field of Fariz's items before you write its licence.

# %%
print(Counter(g["provenance"] for g in FARIZ))


def record_fariz() -> dict:
    # BEGIN SOLUTION
    return {"name": "fariz_golden", "version": content_version(FARIZ), "owner": "Complaints operations lead",
            "licence": "internal for 340 items; vendor_pack_2025, 60 items: unknown", "items": len(FARIZ),
            "language_mix": language_mix(FARIZ),
            "leakage": {"against": "fariz_train.jsonl", "method": "normalised exact match", "hits": len(LEAKED)},
            "status": "blocked: 23 items leaked into training; licence of 60 vendor items unknown"}
    # END SOLUTION


def record_rafid() -> dict:
    # BEGIN SOLUTION
    return {"name": "rafid_golden", "version": content_version(RAFID), "owner": "Director of customer channels",
            "licence": "internal", "items": len(RAFID), "language_mix": language_mix(RAFID),
            "leakage": {"against": "rafid_system_prompt.md", "method": "normalised substring", "hits": len(SHOTS)},
            "status": "blocked: 4 questions are worked examples in the system prompt"}
    # END SOLUTION


def validate(rec: dict) -> list[str]:
    # BEGIN SOLUTION
    out = [f"missing {f}" for f in REQUIRED if f not in rec]
    if rec.get("owner") not in W.ROSTER:
        out.append("owner not in the roster")
    approved = str(rec.get("status", "")).startswith("approved")
    if approved and "unknown" in str(rec.get("licence", "")):
        out.append("approved with an unknown licence")
    if approved and rec.get("leakage", {}).get("hits", 0) > 0:
        out.append("approved with leakage hits")
    return out
    # END SOLUTION


# %%
try:
    recs = [record_fariz(), record_rafid()]
    for r in recs:
        print(json.dumps(r, ensure_ascii=False))
        W.check(validate(r) == [], f"{r['name']}: a valid record")
    bad = {**recs[0], "status": "approved"}
    W.check(len(validate(bad)) == 2, "approving Fariz's set as it is breaks two rules")
    W.write_json(W.artifacts("lab-1-4") / "registry.json", recs)
except NotImplementedError:
    print("(the records are not written yet)")

# %% [markdown]
# ## ✱ Stretch · A record for the grader
#
# A model grader is an instrument too. Write the record the registry should hold for it: the grader prompt's
# version, the model, the calibration set, sensitivity and specificity per language, and the date to re-measure
# them. Day 2, Session 4 uses those numbers.

# %% [markdown]
# ## Check yourself
#
# 1. Why must the version not depend on the order of the lines in the file?
# 2. Fariz's set is blocked. What is the smallest change that would let the complaints operations lead use it next week?
# 3. Rafid's four leaked questions are worked examples, not training data. Why do they still bias the result?
#
# <details><summary>Answers</summary>
#
# 1. Two people who load, sort or rewrite the same set must get the same version; otherwise a result cannot be
#    traced to its data, and a changed set can hide behind an unchanged name.
# 2. Drop the 23 leaked items and the 60 vendor items until the licence is known, publish the remaining 321 items as a new
#    version with its own hash, and say in every result that it is not comparable with v2.
# 3. Rafid answers those four with the example in front of it. They measure whether it can copy, and they inflate
#    the pass rate on exactly the questions the prompt writer thought were important.
#
# </details>
#
# **Carry forward.** Day 3's Fariz criteria run on the 377 items of the set without the leaked ones (supplied).
