# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 4.1 · Six changes, their gates and one exception
#
# Day 4 · Session 1 (Change classes and exceptions) · 25 min.
#
# Six changes to Wadi Noor systems wait for the release board. Not every change needs the whole suite: a reworded
# greeting cannot change what a model knows, and a new hosting region cannot change what a prompt says. You classify
# each change, derive the gates it must pass at its tier, decide the one exception requested, and produce the
# sign-off table the board will use.
#
# **Reference state.** `data/changes/proposed.json` (the six proposals), `evidence_matrix_adopted.json` (the
# evidence each tier needs, as adopted after Day 1) and `class_policy.json` (which evidence each class of change can
# invalidate, the checks each class always needs, who signs, and how long an exception may last). Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · Read the six proposals (3')
# - [ ] 2 · Classify each change (5')
# - [ ] 3 · Gates per class and tier (7')
# - [ ] 4 · The exception and its expiry (6')
# - [ ] 5 · The sign-off table (4')
# - [ ] ✱ Stretch · A change that belongs to two classes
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

import datetime as dt
import textwrap
import pandas as pd
import wadi as W

CH = W.DATA / "changes"
PROPOSED = W.read_json(CH / "proposed.json")
MATRIX = W.read_json(CH / "evidence_matrix_adopted.json")
POLICY = W.read_json(CH / "class_policy.json")
CLASSES = ("prompt", "model", "retrieval", "tool", "provider")
LANGUAGES = {"Rafid": ["ar", "en"], "Fariz": ["ar", "en"], "Raqeeb": [], "Bannaa": []}  # from the inventory, Lab 1.1

# %% [markdown]
# ## 1 · The six proposals (3')

# %%
for c in PROPOSED:
    print(f"{c['id']} · {c['system']} (Tier {c['tier']}) · {c['requested_by']}")
    print(textwrap.indent(textwrap.fill(c["what"], 100), "    "))
    if "exception_requested" in c:
        print("    EXCEPTION REQUESTED:", c["exception_requested"])

# %% [markdown]
# **Look at** CH-6: "same features and code". A retrain on new data is still a new model. And CH-5: nothing about
# the model changes, yet customers' data would be processed outside the Kingdom.
#
# ## 2 · Classify each change (5')
#
# The classes: `prompt` (system prompt, instructions, few-shot examples), `model` (a different model or new
# weights, including a retrain), `retrieval` (index, chunking, sources), `tool` (an action the system can take),
# `provider` (where and by whom the same model is served).
#
# ✏️ **Exercise** · `classify()` returns `{change id: class}` for the six changes.

# %%
def classify() -> dict:
    # BEGIN SOLUTION
    return {"CH-1": "prompt", "CH-2": "model", "CH-3": "retrieval", "CH-4": "tool", "CH-5": "provider",
            "CH-6": "model"}
    # END SOLUTION


# %%
try:
    CLASS = classify()
    ref = W.read_json(W.DATA / "reference" / "change_classes.json")
    wrong = {k: (v, ref[k]) for k, v in CLASS.items() if v != ref[k]}
    print("differences from the office's classification:", wrong or "none")
except NotImplementedError:
    CLASS = W.reference("change_classes")
    print("(safety net: the office's classification)")
W.check(set(CLASS.values()) <= set(CLASSES), "every change has one of the five classes")

# %% [markdown]
# ## 3 · Gates per class and tier (7')
#
# A gate is evidence that the class of change can invalidate **and** the tier requires before release, plus the
# checks the class always needs whatever the tier.
#
# ✏️ **Exercise** · `gates(cls, tier)` returns the list of gates: the evidence types in
# `POLICY["triggers"][cls]` whose `MATRIX[str(tier)][type]["before"]` is `"required"`, followed by
# `POLICY["own_checks"][cls]`. As in Lab 1.3, subgroup slices by language apply only to a system that serves two
# languages (`LANGUAGES`): Raqeeb and Bannaa serve no text.

# %%
def gates(cls: str, tier: int, languages: list[str]) -> list[str]:
    # BEGIN SOLUTION
    m = MATRIX[str(tier)]
    ev = [e for e in POLICY["triggers"][cls] if m[e]["before"] == "required"]
    if len(languages) < 2:
        ev = [e for e in ev if e != "subgroup"]
    return ev + POLICY["own_checks"][cls]
    # END SOLUTION


# %%
try:
    G = {c["id"]: gates(CLASS[c["id"]], c["tier"], LANGUAGES[c["system"]]) for c in PROPOSED}
except NotImplementedError:
    G = {}
    for c in PROPOSED:
        cls, m = CLASS[c["id"]], MATRIX[str(c["tier"])]
        ev = [e for e in POLICY["triggers"][cls] if m[e]["before"] == "required"]
        if len(LANGUAGES[c["system"]]) < 2:
            ev = [e for e in ev if e != "subgroup"]
        G[c["id"]] = ev + POLICY["own_checks"][cls]
    print("(safety net: gates computed for you)")
for k, v in G.items():
    print(f"{k} ({CLASS[k]}):", "; ".join(v))
W.check("human_review" in G["CH-2"] and "human_review" not in G["CH-6"],
        "a Tier 1 model change needs human review; a Tier 2 retrain does not")
W.check(any("data protection" in g for g in G["CH-5"]), "the provider change triggers a data protection review")
W.check("subgroup" not in G["CH-6"] and "subgroup" in G["CH-1"], "language slices apply to Rafid, not to Raqeeb")
print(f"\nminimum golden-set items: Tier 1 {MATRIX['min_items']['1']}, Tier 2 {MATRIX['min_items']['2']}")

# %% [markdown]
# **Look at** CH-1 and CH-2, both on Rafid, Tier 1. The prompt change does not re-run the capability suite: a
# greeting cannot change what the model knows. It does re-run subgroup and adversarial checks, because wording can
# change how the model treats Arabic speakers or how easily it is talked out of its rules.
#
# ## 4 · The exception and its expiry (6')
#
# CH-3 asks to ship the new retrieval index without the subgroup evaluation, because the old index is giving
# customers the old tariff today (INC-2611). An exception is a decision with an owner, a compensating control, an
# expiry no later than the policy's maximum for the tier, and a follow-up that closes it.
#
# ✏️ **Exercise** · `exception()` returns a dict: `change`, `skips`, `decision` (`granted` or `refused`),
# `reason`, `owner`, `compensating_control`, `expires_on` (ISO date), `follow_up`, `signers`.

# %%
CH3 = next(c for c in PROPOSED if c["id"] == "CH-3")


def exception() -> dict:
    # BEGIN SOLUTION
    asked = dt.date.fromisoformat(CH3["exception_requested"]["requested_on"])
    days = POLICY["exception_max_days"][str(CH3["tier"])]
    return {"change": "CH-3", "skips": CH3["exception_requested"]["skip"], "decision": "granted",
            "reason": "the current index gives customers a wrong tariff now; waiting costs more than the skipped check",
            "owner": "Director of customer channels",
            "compensating_control": "the INC-2611 regression cases pass before release, and the Arabic billing slice "
                                    "is graded daily (40 sampled chats) until the subgroup evaluation is done",
            "expires_on": (asked + dt.timedelta(days=days)).isoformat(),
            "follow_up": "subgroup evaluation by language and customer group on the new index, reported to the board "
                         "before the expiry; if it fails, roll back to the old index with a tariff override",
            "signers": POLICY["signers"][str(CH3["tier"])]}
    # END SOLUTION


# %%
try:
    EXC = exception()
    asked = dt.date.fromisoformat(CH3["exception_requested"]["requested_on"])
    span = (dt.date.fromisoformat(EXC["expires_on"]) - asked).days
    W.check(0 < span <= POLICY["exception_max_days"][str(CH3["tier"])], f"the expiry is {span} days after the request")
    W.check(all(EXC.get(k) for k in ("owner", "compensating_control", "follow_up")),
            "an owner, a compensating control and a follow-up")
    W.check("chief risk officer" in EXC["signers"], "a Tier 1 exception is signed by the chief risk officer")
    W.write_json(W.artifacts("lab-4-1") / "exception_CH-3.json", EXC)
except NotImplementedError:
    EXC = None
    print("(exception is not written yet) A Tier 1 exception may last at most "
          f"{POLICY['exception_max_days']['1']} days.")

# %% [markdown]
# ## 5 · The sign-off table (4')
#
# ✏️ **Exercise** · `signoff()` returns one row per change: `change`, `system`, `tier`, `class`, `gates` (joined
# with "; "), `signers` (the tier's signers plus the class's extra signers), `exception` (the expiry date or "").

# %%
def signoff() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for c in PROPOSED:
        cls = CLASS[c["id"]]
        signers = POLICY["signers"][str(c["tier"])] + POLICY["extra_signers"].get(cls, [])
        rows.append({"change": c["id"], "system": c["system"], "tier": c["tier"], "class": cls,
                     "gates": "; ".join(G[c["id"]]), "signers": ", ".join(signers),
                     "exception": EXC["expires_on"] if EXC and EXC["change"] == c["id"] else ""})
    return pd.DataFrame(rows)
    # END SOLUTION


# %%
try:
    T = signoff()
    with pd.option_context("display.max_colwidth", 70, "display.width", 200):
        print(T.to_string(index=False))
    W.check("data protection officer" in T.set_index("change").loc["CH-5", "signers"],
            "the data protection officer signs the provider change")
    T.to_csv(W.artifacts("lab-4-1") / "signoff.csv", index=False)
except NotImplementedError:
    print("(signoff is not written yet)")

# %% [markdown]
# ## ✱ Stretch · A change that belongs to two classes
#
# The platform engineer proposes to move Rafid to a new model **and** shorten its system prompt in the same release. Write
# `gates_for(classes, tier, languages)` for a change of several classes. Is the union of the gates enough, or should the board
# ask for the two changes to ship separately? What does shipping them together cost when a gate fails?

# %% [markdown]
# ## Check yourself
#
# 1. Why does the prompt change on Rafid not need the capability suite, while the retrain on Raqeeb does?
# 2. The provider change keeps the same model and prompt. Why does it still need a regression run?
# 3. The director of customer channels asks to extend the CH-3 exception by another two weeks. What should the board ask first?
#
# <details><summary>Answers</summary>
#
# 1. A prompt shapes how the model uses what it knows; a retrain changes what it knows. The class decides which
#    evidence a change can invalidate.
# 2. "The same model" served by another provider can differ in version, quantisation, defaults and limits. A
#    regression run is the cheap way to see that nothing moved; the data protection review is the expensive part.
# 3. Whether the follow-up ran, and if not, why. An exception that is extended without its follow-up has become the
#    policy.
#
# </details>
#
# **Carry forward.** In the capstone, the evidence matrix of your system should say which gates each class of
# change triggers, in this shape.
