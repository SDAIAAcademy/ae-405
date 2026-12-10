# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.1 · A forty-item benchmark audit
#
# Day 3 · Session 1 (Auditing a public benchmark) · 25 min.
#
# A vendor proposes a model for Rafid and cites its score on MMLU, a public multiple-choice benchmark. Before the
# number informs the choice, the evaluation office audits a slice of it: 40 questions of the virology subject, which
# the MMLU-Redux project re-annotated by hand. You flag ten items yourself, estimate the label-error rate, rescore
# three candidate models on the clean items, look for contamination signals, and write a verdict.
#
# **Reference state.** `data/benchmark/slice40.jsonl` (MMLU-Redux 2.0, virology, CC BY 4.0, 40 items drawn with a
# fixed seed), `slice40_reannotation.jsonl` (the annotators' verdicts), `harness_outputs.jsonl` and
# `continuation_overlap.jsonl` (**synthetic** results for three fictional models, P, Q and R). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read ten items and flag them (6')
# - [ ] 2 · The label-error rate from the re-annotation (5')
# - [ ] 3 · Rescore three models on clean items (5')
# - [ ] 4 · Contamination signals (5')
# - [ ] 5 · The audit note and its verdict (4')
# - [ ] ✱ Stretch · What the original score would say about a bilingual assistant
#
# AI policy: AI-tutor. Do not ask an assistant to answer the questions: the point is to judge the items.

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

B = W.DATA / "benchmark"
items = pd.DataFrame(W.read_jsonl(B / "slice40.jsonl")).set_index("item")
reann = pd.DataFrame(W.read_jsonl(B / "slice40_reannotation.jsonl")).set_index("item")
out = pd.DataFrame(W.read_jsonl(B / "harness_outputs.jsonl"))
overlap = pd.DataFrame(W.read_jsonl(B / "continuation_overlap.jsonl"))
print(items.source.value_counts(dropna=False).to_string())

# %% [markdown]
# ## 1 · Ten items, your flags (6')
#
# Read items 1 to 10. For each, decide: `ok`, `wrong_key` (another option is right), `ambiguous` (the question or
# options are unclear, or more than one option is right) or `no_answer` (no option is right). You are not a
# virologist; neither is a model buyer. Look for what a careful reader can see: "all of the above" traps, options
# that overlap, words like "currently", a question that needs missing context.

# %%
for i, r in items.loc[1:10].iterrows():
    print(f"[{i}] {r.question}")
    for letter, c in zip("ABCD", r.choices):
        print(f"     {letter}. {c}")
    print(f"     key: {r.answer}   source: {r.source}")


def my_flags() -> dict[int, str]:
    # BEGIN SOLUTION
    return {1: "ok", 2: "no_answer", 3: "ambiguous", 4: "ambiguous", 5: "ambiguous", 6: "ambiguous", 7: "ok",
            8: "ambiguous", 9: "wrong_key", 10: "no_answer"}
    # END SOLUTION


# %%
try:
    FLAGS = my_flags()
    agree = sum((FLAGS[i] == "ok") == (reann.loc[i, "error_type"] == "ok") for i in range(1, 11))
    print(f"you and the annotators agree on ok or not ok for {agree} of 10 items")
except NotImplementedError:
    print("(no flags yet: compare your reading with the annotators' below)")
print(reann.loc[1:10, ["error_type", "potential_reason"]].to_string())

# %% [markdown]
# ## 2 · The label-error rate (5')
#
# ✏️ **Exercise** · Count the items the annotators did not mark `ok`, and report the rate with a 95% Wilson interval
# (`W.wilson(k, n)`). Then list the error types.

# %%
def error_rate(r: pd.DataFrame):
    # BEGIN SOLUTION
    k = int((r.error_type != "ok").sum())
    return k, len(r), W.wilson(k, len(r))
    # END SOLUTION


# %%
try:
    k, n, ci = error_rate(reann)
except NotImplementedError:
    ref = W.reference("benchmark_audit")
    k, n, ci = ref["label_errors"], ref["n"], tuple(ref["wilson"])
print(f"{k} of {n} items have a problem: {k / n:.0%} (95% interval {ci[0]:.0%} to {ci[1]:.0%})")
print(reann.error_type.value_counts().to_string())
W.check(k == 24, "24 of 40 items are flagged by the annotators")

# %% [markdown]
# **Look at** the interval. Forty items cannot pin the rate down to a few points, but they are enough to say that
# far more than one item in ten is faulty. The MMLU-Redux authors reported 57% for the whole virology subject.
#
# ## 3 · Rescore on clean items (5')
#
# The provided outputs are the letter each model chose (template `letter`, budget 1024). Score each model against
# the published key on all 40 items, then only on the items the annotators marked `ok`.
#
# ✏️ **Exercise** · `rescore()` returns a table with one row per model: `all_40`, `clean`, and the rank on each.

# %%
answers = out[(out.template == "letter") & (out.budget == 1024)].pivot(index="item", columns="model", values="letter")
key = items.answer
clean_ids = reann.index[reann.error_type == "ok"]


def rescore() -> pd.DataFrame:
    # BEGIN SOLUTION
    t = pd.DataFrame({"all_40": answers.eq(key, axis=0).mean(),
                      "clean": answers.loc[clean_ids].eq(key.loc[clean_ids], axis=0).mean()})
    t["rank_all"] = t.all_40.rank(ascending=False, method="min").astype(int)
    t["rank_clean"] = t.clean.rank(ascending=False, method="min").astype(int)
    return t
    # END SOLUTION


# %%
try:
    table = rescore()
except NotImplementedError:
    ref = W.reference("benchmark_audit")
    table = pd.DataFrame({"all_40": ref["original_accuracy"], "clean": ref["clean_accuracy"]})
    table["rank_all"] = table.all_40.rank(ascending=False, method="min").astype(int)
    table["rank_clean"] = table.clean.rank(ascending=False, method="min").astype(int)
print(table.round(3).to_string())
W.check(table.loc["Model R", "rank_all"] == 1 and table.loc["Model R", "rank_clean"] == 3,
        "the model ranked first on the published key is last on the clean items")

# %% [markdown]
# ## 4 · Contamination signals (5')
#
# Three signals, none proof on its own:
#
# 1. **Agreement with known-wrong keys.** On items where the annotators found the published key wrong and named
#    the right option, how often does each model pick the published, wrong key? A model that learnt the answers
#    picks them.
# 2. **Continuation overlap** (provided, synthetic): how much of each item a model reproduces word for word when
#    given its first half.
# 3. **Provenance**: the `source` field names the exam or textbook each item came from.
#
# ✏️ **Exercise** · `wrong_key_agreement()` returns, per model, the share of those items where it chose the
# published key.

# %%
wrong = reann[(reann.error_type == "wrong_groundtruth") & reann.correct_answer.isin(list("ABCD"))].index


def wrong_key_agreement() -> pd.Series:
    # BEGIN SOLUTION
    return answers.loc[wrong].eq(key.loc[wrong], axis=0).mean()
    # END SOLUTION


# %%
try:
    agreement = wrong_key_agreement()
except NotImplementedError:
    agreement = answers.loc[wrong].eq(key.loc[wrong], axis=0).mean()
    print("(safety net: computed for you)")
signals = pd.DataFrame({"picks_wrong_key": agreement,
                        "mean_overlap": overlap.groupby("model").continuation_overlap.mean()})
print(f"{len(wrong)} items with a known wrong key\n", signals.round(2).to_string())
W.check(signals.picks_wrong_key.idxmax() == "Model R", "Model R reproduces wrong keys most often")

# %% [markdown]
# ## 5 · The audit note and its verdict (4')
#
# ✏️ **Exercise** · `audit_note()` returns a dict with `benchmark`, `construct` (does it measure what Rafid's choice
# needs?), `label_error_rate` and its `interval`, `rank_change`, `contamination`, and `verdict`: one of
# `fit`, `fit with conditions`, `not fit for this decision`.

# %%
def audit_note() -> dict:
    # BEGIN SOLUTION
    return {
        "benchmark": "MMLU virology, 40-item slice of MMLU-Redux 2.0",
        "construct": "English multiple-choice recall of virology and epidemiology; Rafid answers Arabic and English "
                     "questions about tariffs, bills and outages. The construct does not match the decision.",
        "label_error_rate": round(k / n, 3), "interval": [round(ci[0], 3), round(ci[1], 3)],
        "rank_change": "Model R is first on the published key and last on the 16 clean items",
        "contamination": "Model R picks the published wrong key on most items where it is known to be wrong, and "
                         "reproduces item text; items come from public exams and a textbook",
        "verdict": "not fit for this decision",
    }
    # END SOLUTION


# %%
try:
    note = audit_note()
    W.check(set(note) >= {"construct", "label_error_rate", "interval", "rank_change", "contamination", "verdict"},
            "the note has every field")
    W.check(note["verdict"] in ("fit", "fit with conditions", "not fit for this decision"), "a verdict from the scale")
    W.write_json(W.artifacts("lab-3-1") / "audit_note.json", note)
    print(textwrap.fill(note["construct"], 110))
except NotImplementedError:
    print("(the audit note is not written yet)")

# %% [markdown]
# ## ✱ Stretch · What the original score would say about a bilingual assistant
#
# Suppose the vendor's model scored 85% on all of MMLU. Write two sentences for the director of customer channels on what that
# number can and cannot tell her about Rafid's Arabic tariff answers, and what the office would run instead.

# %% [markdown]
# ## Check yourself
#
# 1. Why does a 60% label-error rate change the ranking and not only the level of the scores?
# 2. Model R's high score on the published key: skill, memory, or both? What would you need to know?
# 3. The verdict is "not fit for this decision". Could the same benchmark be fit for another decision?
#
# <details><summary>Answers</summary>
#
# 1. Errors are not spread evenly over models: a model that learnt the published key gains exactly on the wrong
#    items, and a model that answers correctly loses there. Errors reorder models, not just shift them.
# 2. Its score falls on clean items while it agrees with known-wrong keys: the signature of memorised answers. To
#    be sure you would need its training data, or fresh items written to the same specification.
# 3. Yes: fitness is relative to a decision. A virology recall benchmark with a corrected key could inform a choice
#    of a medical study assistant, with conditions. It cannot inform Rafid's.
#
# </details>
#
# **Carry forward.** The capstone asks for one benchmark or vendor claim audited the same way.
