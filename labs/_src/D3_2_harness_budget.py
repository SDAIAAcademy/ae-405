# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "httpx>=0.28"]
# ///
# %% [markdown]
# # Lab 3.2 · Harness and budget effects
#
# Day 3 · Session 2 (Harness and budget effects) · 25 min.
#
# The vendor's published results used one prompt template and a generous token budget. Wadi Noor's shared harness
# uses another template and a short budget, to keep evaluation cheap. You score the provided outputs of three models
# under two templates and two budgets with two ways of reading the answer, rank the models in each setting, re-run
# one cell with a model, and record how far the ranking moves.
#
# **Reference state.** `data/benchmark/harness_outputs.jsonl`: the raw replies of three fictional models (P, Q, R)
# to the 40 slice items under template `letter` ("answer with the letter only") and `reason` ("think, then end with
# Answer: X"), at budgets of 64 and 1,024 tokens. **The replies are synthetic.** Nothing from another lab.
#
# **Which model answers the re-run.** With `WN_PROVIDER=openrouter` and a key, the cell is sent to a free hosted
# model (`WN_MODEL`); otherwise the scripted stand-in replays the provided replies with seeded variation. The
# notebook prints which one ran.
#
# **Tasks**
# - [ ] 1 · Read the provided outputs (3')
# - [ ] 2 · Strict and lenient answer extraction (6')
# - [ ] 3 · Twelve cells and their rankings (6')
# - [ ] 4 · Re-run one cell with the model (6')
# - [ ] 5 · The rank change, recorded (4')
# - [ ] ✱ Stretch · A budget that is fair to every model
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

import re
import pandas as pd
import wadi as W

B = W.DATA / "benchmark"
items = pd.DataFrame(W.read_jsonl(B / "slice40.jsonl")).set_index("item")
out = pd.DataFrame(W.read_jsonl(B / "harness_outputs.jsonl"))
KEY = items.answer.to_dict()

# %% [markdown]
# ## 1 · The provided outputs (3')

# %%
for (m, t, b), g in out.groupby(["model", "template", "budget"]):
    print(f"{m} | {t:6s} | {b:4d} | {g.output.iloc[0][-90:]!r}")

# %% [markdown]
# **Look at** the endings. At 64 tokens some `reason` replies stop mid-sentence, before "Answer:". Model Q sometimes
# answers the `letter` template with a sentence.
#
# ## 2 · Strict and lenient extraction (6')
#
# ✏️ **Exercise** · `extract(text, template, mode)` returns a letter or None.
# - **strict**: template `letter` accepts a reply that is exactly one letter A to D; template `reason` accepts only a
#   reply that ends with `Answer: X`;
# - **lenient**: the last standalone capital A to D anywhere in the reply.

# %%
def extract(text: str, template: str, mode: str):
    # BEGIN SOLUTION
    t = text.strip()
    if mode == "strict":
        if template == "letter":
            return t if re.fullmatch(r"[ABCD]", t) else None
        m = re.search(r"Answer: ([ABCD])\s*$", t)
        return m.group(1) if m else None
    found = re.findall(r"\b([ABCD])\b", t)
    return found[-1] if found else None
    # END SOLUTION


# %%
try:
    W.check(extract("The correct answer is (B).", "letter", "strict") is None, "strict rejects a sentence")
    W.check(extract("The correct answer is (B).", "letter", "lenient") == "B", "lenient finds the letter")
    W.check(extract("... so the choice is C. Answer: C", "reason", "strict") == "C", "strict reads Answer: X")
    extractor = extract
except NotImplementedError:
    extractor = None
    print("(extract is not written yet: the grid below uses the supplied reference)")

# %% [markdown]
# ## 3 · Twelve cells and their rankings (6')
#
# A cell is one model under one template and one budget. Score each cell with each extractor, then rank the three
# models within every setting (template, budget, extractor).

# %%
if extractor:
    out["pred"] = [extractor(r.output, r.template, "strict") for r in out.itertuples()]
    out["pred_lenient"] = [extractor(r.output, r.template, "lenient") for r in out.itertuples()]
    out["ok"] = [p == KEY[i] for p, i in zip(out.pred, out["item"])]
    out["ok_lenient"] = [p == KEY[i] for p, i in zip(out.pred_lenient, out["item"])]
    grid = out.groupby(["template", "budget", "model"])[["ok", "ok_lenient"]].mean().rename(
        columns={"ok": "strict", "ok_lenient": "lenient"})
else:
    ref = W.reference("harness_grid")
    grid = pd.DataFrame([{"model": k.split("|")[0], "template": k.split("|")[1], "budget": int(k.split("|")[2]),
                          k.split("|")[3]: v} for k, v in ref.items()]).groupby(["template", "budget", "model"]).first()
ranks = grid.groupby(level=["template", "budget"]).rank(ascending=False, method="min").astype(int)
print(grid.join(ranks.add_suffix("_rank")).to_string())

# %% [markdown]
# ## 4 · Re-run one cell (6')
#
# A provided result is a claim until you reproduce it. Re-run Model Q under template `reason` at 64 tokens: the
# same prompt for all 40 items, the same budget, strict extraction. Compare with the provided score and its Wilson
# interval.

# %%
TEMPLATES = {"letter": "Answer with the letter of the correct option only.",
             "reason": "Think step by step, then end your reply with 'Answer: X' where X is a letter."}


def prompt(item_id: int, template: str) -> str:
    r = items.loc[item_id]
    opts = "\n".join(f"{l}. {c}" for l, c in zip("ABCD", r.choices))
    return f"[item {item_id}] {r.question}\n{opts}\n\n{TEMPLATES[template]}"


def rerun(model: str, template: str, budget: int) -> float:
    # BEGIN SOLUTION
    stand_in = W.standin_benchmark(model, template, budget)
    hits = 0
    for i in items.index:
        reply = W.complete(prompt(i, template), max_tokens=budget, stand_in=stand_in)
        hits += extract(reply, template, "strict") == KEY[i]
    return hits / len(items)
    # END SOLUTION


# %%
print("re-run answered by:", f"hosted model {W.MODEL}" if W.hosted() else "the scripted stand-in (no key set)")
provided = float(grid.loc[("reason", 64, "Model Q"), "strict"])
lo, hi = W.wilson(round(provided * 40), 40)
try:
    again = rerun("Model Q", "reason", 64)
    print(f"provided {provided:.3f} (95% {lo:.3f} to {hi:.3f}); re-run {again:.3f}")
    if not W.hosted():
        W.check(lo <= again <= hi, "the re-run lands inside the provided result's interval")
except NotImplementedError:
    again = None
    print("(rerun is not written yet)")

# %% [markdown]
# ## 5 · The rank change, recorded (4')
#
# Two harness configurations matter for the audit note: the vendor's (`reason`, 1,024 tokens) and Wadi Noor's
# shared harness (`reason`, 64 tokens), both read strictly.
#
# ✏️ **Exercise** · `rank_change()` returns a table with each model's strict score and rank under both, and
# `moved`, the change in rank.

# %%
def rank_change() -> pd.DataFrame:
    # BEGIN SOLUTION
    v = grid.loc[("reason", 1024), "strict"]
    s = grid.loc[("reason", 64), "strict"]
    t = pd.DataFrame({"vendor_1024": v, "shared_64": s})
    t["rank_vendor"] = t.vendor_1024.rank(ascending=False, method="min").astype(int)
    t["rank_shared"] = t.shared_64.rank(ascending=False, method="min").astype(int)
    t["moved"] = t.rank_vendor - t.rank_shared
    return t
    # END SOLUTION


# %%
try:
    rc = rank_change()
    print(rc.round(3).to_string())
    W.check(rc.loc["Model Q", "rank_vendor"] == 3 and rc.loc["Model Q", "rank_shared"] == 1,
            "Model Q moves from last to first when the budget shrinks")
    W.write_json(W.artifacts("lab-3-2") / "rank_change.json",
                 {"table": rc.reset_index().to_dict(orient="records"), "rerun": again,
                  "rerun_by": W.MODEL if W.hosted() else "stand-in"})
except NotImplementedError:
    print("(rank_change is not written yet)")

# %% [markdown]
# ## ✱ Stretch · A budget that is fair to every model
#
# Find, from the provided replies at 1,024 tokens, the longest `reason` reply each model needed
# (`W.count_tokens`). Which budget would let every model finish? What does that budget cost per 1,000 items at your
# provider's price, and is that the right trade?

# %%
long = out[(out.template == "reason") & (out.budget == 1024)].assign(tokens=lambda d: d.output.map(W.count_tokens))
print(long.groupby("model").tokens.max().to_string())

# %% [markdown]
# ## Check yourself
#
# 1. Name the three harness choices that moved the scores in this lab.
# 2. Model Q is first under one setting and last under another. Which ranking do you report?
# 3. The re-run did not reproduce the provided score exactly. When should that worry you?
#
# <details><summary>Answers</summary>
#
# 1. The template (letter or reason), the answer extraction (strict or lenient), and the token budget (which cut
#    verbose models off before their answer).
# 2. The one that matches how Wadi Noor will run the model, with the setting stated, and both if they disagree: the
#    disagreement is itself the finding. A ranking without its harness is not a result.
# 3. When the difference is outside the provided result's interval, or larger than the gaps between models. A small
#    difference inside the interval is the noise of a re-run.
#
# </details>
