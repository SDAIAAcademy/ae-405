# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 4.4 · Five minutes before the board
#
# Day 4 · Session 4 (Briefing a release board) · 25 min.
#
# Thursday morning. The release board of Wadi Noor: the chief risk officer (chair), the data
# protection officer and the director of customer channels (owner of Rafid). You have five minutes to brief Rafid
# 3.2 from its scorecard, then two challenges. You write the briefing, check its length and that every number in it
# is on the scorecard, prepare the two answers, and present.
#
# **Reference state.** `data/release/scorecard_reference.md` (the scorecard the board received) and
# `board_challenges.json`. Nothing from another lab: you may brief from your own Lab 4.3 page instead, if it holds
# the same numbers.
#
# **Tasks**
# - [ ] 1 · Read the scorecard and the two challenges (3')
# - [ ] 2 · Write the briefing (8')
# - [ ] 3 · Check its length and its numbers (4')
# - [ ] 4 · Answer the two challenges (5')
# - [ ] 5 · Present to the board (5')
# - [ ] ✱ Stretch · Brief the same decision for the customer channels team
#
# AI policy: AI-off for steps 2 and 4. The briefing and the answers are spoken by you; write them yourself.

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
import textwrap
import wadi as W

REL = W.DATA / "release"
CARD = (REL / "scorecard_reference.md").read_text(encoding="utf-8")
CHALLENGES = W.read_json(REL / "board_challenges.json")
WPM = 130  # a measured speaking pace for a briefing with numbers

# %% [markdown]
# ## 1 · The scorecard and the two challenges (3')

# %%
print(CARD)
for c in CHALLENGES:
    print(f"{c['id']} · {c['from']}: {c['challenge']}")

# %% [markdown]
# ## 2 · Write the briefing (8')
#
# Five minutes, in this order: **the decision** you ask the board to take; **the evidence** (what was measured, on
# what); **the uncertainty** (the intervals that matter); **the residual risk** (who may be harmed, how much, how
# sure); **the cost**; **the conditions** you propose. Say each number once, with its interval where it has one.
#
# ✏️ **Exercise** · `briefing()` returns the text you will say.

# %%
def briefing() -> str:
    # BEGIN SOLUTION
    return """\
I ask the board to approve Rafid 3.2 with one condition: Arabic priority-care conversations stay on the current model until we have evaluated 150 more of those items.

What changed: Rafid moves from Model Q to Model P, with the same prompt and the same retrieval. This is a Tier 1 system, owned by the director of customer channels. We evaluated it on 600 items from 100 documents of the tariff book, 3 samples each, and compared the two models on the same items.

The evidence. Overall, the pass rate rises by 3.2 points, and the 95% interval runs from +0.8 to +5.3, so the gain is real. In English the gain is 7.1 points. In Arabic it is 0.3 points, between -2.8 and +3.5: no gain we can show, and no loss larger than our 4-point margin. Both blocking checks pass, under criteria fixed in October before these results existed.

The uncertainty, and the risk that remains. One group worries us. For Arabic-speaking priority-care customers, the estimate is a drop of 6.3 points. We have only 53 items for them, so the interval is wide: from a drop of 15.2 points to a gain of 2.1. We cannot say they are worse off, and we cannot rule out that they are much worse off. These are the customers who can least afford a wrong answer about their bill.

The cost. The new model is cheaper: SAR 0.024 per conversation instead of 0.031. Per conversation that actually answers the customer correctly, the cost falls from 0.040 to 0.029.

So the decision is not ship or wait. It is: take the gain for the 547 other items' worth of customers now, and protect the one group we cannot yet measure well. The condition routes Arabic priority-care conversations to the current model. It is signed by the system owner and the chief risk officer, and it ends when 150 more items for that group have been evaluated.

Two limits. The items are written from the tariff book, not taken from real chats, and the voice channel was not tested. Monitoring after release will grade Arabic billing every week, the slice where the October incident was found.

I recommend approval with the condition."""
    # END SOLUTION


# %%
try:
    TEXT = briefing()
except NotImplementedError:
    TEXT = ""
    print("(the briefing is not written yet)")

# %% [markdown]
# ## 3 · Check its length and its numbers (4')
#
# Five minutes at about 130 words a minute is 650 words. Every number you say must be on the scorecard: a number the
# board cannot find on the page is a number it cannot check.
#
# ✏️ **Exercise** · `untraced(text, card)` returns the numbers in `text` that do not appear on the card. Compare
# numbers without their sign, and write -15.2 and +15.2 alike as 15.2.

# %%
NUM = re.compile(r"\d+(?:[.,]\d+)?")


def untraced(text: str, card: str) -> list[str]:
    # BEGIN SOLUTION
    on_card = {n.replace(",", "") for n in NUM.findall(card)}
    return [n for n in NUM.findall(text) if n.replace(",", "") not in on_card]
    # END SOLUTION


# %%
words = len(TEXT.split())
print(f"{words} words: about {words / WPM:.1f} minutes at {WPM} words a minute")
try:
    missing = untraced(TEXT, CARD)
    print("numbers not on the scorecard:", missing or "none")
    if TEXT:
        W.check(words <= 650, "five minutes or less")
except NotImplementedError:
    print("(untraced is not written yet)")

# %% [markdown]
# **Look at** what the check finds. In the solution's first draft it found one number: "547 other items' worth of customers". It is
# 600 minus 53, so it looks safe; it is not on the page, and it says nothing about customers, because items are test
# questions, not people. The fix is to drop it, not to add it to the scorecard.
#
# ✏️ **Exercise** · `fix(text)` returns the briefing with every untraced number removed or replaced by one on the
# card.

# %%
def fix(text: str) -> str:
    # BEGIN SOLUTION
    return text.replace("take the gain for the 547 other items' worth of customers now",
                        "take the gain for everyone else now")
    # END SOLUTION


# %%
try:
    TEXT = fix(TEXT)
    missing = untraced(TEXT, CARD)
    print("after the fix, numbers not on the scorecard:", missing or "none")
    if TEXT:
        W.check(not missing, "every number traces to the scorecard")
        (W.artifacts("lab-4-4") / "briefing.txt").write_text(TEXT, encoding="utf-8")
except NotImplementedError:
    pass

# %% [markdown]
# ## 4 · Answer the two challenges (5')
#
# A good answer takes under a minute: it agrees with what is true in the challenge, gives the number that answers it,
# and ends on the condition or the decision.
#
# ✏️ **Exercise** · `answers()` returns `{"Q1": ..., "Q2": ...}`, each 120 words or fewer, each with at least one
# number from the scorecard and none that is not on it.

# %%
def answers() -> dict:
    # BEGIN SOLUTION
    return {
        "Q1": "Waiting has a cost too. For everyone except Arabic priority-care customers, the evidence is clear: "
              "+3.2 points overall, with an interval from +0.8 to +5.3, at a lower cost. Waiting holds that back from "
              "all of them to learn about one group of 53 items. The condition lets us do both: the group we are "
              "unsure about stays on the current model, and we collect 150 more items for it. When those are "
              "evaluated, the board decides for that group with an interval we can act on.",
        "Q2": "No drop is acceptable for them without evidence, and that is why we do not ask you to accept one. The "
              "estimate is -6.3 points, and the interval runs from -15.2 to +2.1: it may be no drop, it may be a "
              "large one. Under the condition, they keep the current model, so their service does not change. If the "
              "next 150 items show a loss beyond the 4-point margin, they stay on it."}
    # END SOLUTION


# %%
try:
    ANS = answers()
    for q in CHALLENGES:
        a = ANS[q["id"]]
        nums, miss = NUM.findall(a), untraced(a, CARD)
        print(f"{q['id']} ({len(a.split())} words; numbers {nums}; untraced {miss or 'none'})")
        print(textwrap.indent(textwrap.fill(a, 100), "   "))
        W.check(len(a.split()) <= 120 and nums and not miss, f"{q['id']}: short, with traced numbers")
    W.write_json(W.artifacts("lab-4-4") / "answers.json", ANS)
except NotImplementedError:
    print("(answers are not written yet)")

# %% [markdown]
# ## 5 · Present to the board (5')
#
# In the room: stand, brief for five minutes with the scorecard on the screen, and take the two challenges from the
# two people playing the chief risk officer and the data protection officer. The observer times you and notes every number that was not on the page.
#
# ## ✱ Stretch · Brief the same decision for the customer channels team
#
# The customer channels team runs the chat queues. They do not decide the release; they must route Arabic
# priority-care chats differently from Thursday. Write the same decision for them in under 150 words. Which numbers
# do they need, and which would only confuse them?

# %% [markdown]
# ## Check yourself
#
# 1. Why does the briefing start with the decision and not with the method?
# 2. The chief risk officer asks "so is it better or not?" What is the shortest true answer?
# 3. A board member asks for a number that is not on the scorecard. What do you do?
#
# <details><summary>Answers</summary>
#
# 1. The board's job is the decision. Hearing it first, they listen to the evidence as reasons for or against it,
#    rather than waiting to learn why they are being told.
# 2. "Better overall and in English; no measurable change in Arabic; for Arabic priority-care customers we cannot
#    tell yet, so they stay on the current model."
# 3. Say it is not on the page, give it after the meeting with its interval and source, and do not estimate it in
#    the room. A number said in a board meeting becomes a number in the minutes.
#
# </details>
#
# **Carry forward.** The capstone defence is this briefing for your own programme, ten minutes, with a candidate the
# panel brings.
