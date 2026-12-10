# Answer key

The results each lab's solution reaches at full size (`WN_QUICK=0`). Bootstrap bounds can differ by a few tenths of a
point between machines and in quick mode; the estimates do not. Model calls (Lab 3.2 step 4, Lab 4.2 stretch) are
from the scripted stand-in.

## Day 1 · Evaluation as a system

| Lab | Result |
|---|---|
| 1.1 Inventory | Four systems after reconciling aliases; Bannaa is missing from the IT asset list. Changes in the last 90 days: Rafid 7, Fariz 1, Raqeeb 3, Bannaa 11. Missing evidence: Rafid subgroup; Fariz monitoring, regression, subgroup; Raqeeb regression; Bannaa capability, monitoring, regression. |
| 1.2 Tiering | Tier 1: S01, S02, S07, S08. Tier 3: S06, S09. The rest Tier 2. Disagreements with the neighbour on S07 (impact) and S10 (likelihood). |
| 1.3 Evidence matrix | Monotone by tier, human review at Tier 1, slices at every tier; S13 is Tier 1 and S14 Tier 3; the matrix is applied to the four systems and the two new ones and compared with a second reviewer. |
| 1.4 Registry | 23 Fariz golden items leaked into training (found after normalisation, none by exact match); 4 Rafid golden questions in the system prompt (RG-0018, RG-0089, RG-0152, RG-0241); 60 vendor items with an unknown licence. Arabic share: Fariz 60%, Rafid 46.7%. |

## Day 2 · Statistics of evaluations

| Lab | Result |
|---|---|
| 2.1 Clustered errors | Pass rate 0.781; naive standard error 0.012, clustered 0.025; design effect about 4.6. Arabic 0.723, English 0.828. |
| 2.2 Repeated trials | Within-item variance 0.140, between-item 0.031. Every trial 0.431, any trial 0.993. |
| 2.3 Paired comparison | B minus A +0.039, paired interval (+0.021, +0.059); unpaired (-0.027, +0.107). About 1,170 Arabic items to detect 2 points (s_d 0.244, 80% power). |
| 2.4 Grader correction | Arabic: observed 0.755, sensitivity 0.910, specificity 0.636, corrected 0.716. English: 0.759, 0.925, 0.909, corrected 0.800. |

## Day 3 · Benchmarks and release criteria

| Lab | Result |
|---|---|
| 3.1 Benchmark audit | 24 of 40 items have a problem: 60% (45% to 74%). On the published key R 0.700, P 0.575, Q 0.500; on the 16 clean items P 0.875, Q 0.812, R 0.688. R picks the known-wrong key on 60% of 15 items (P and Q 13%). Verdict: not fit for this decision. |
| 3.2 Harness and budget | Q strict 0.25 and lenient 0.50 on the letter template. Reason template, strict: at 1,024 tokens R 0.700, P 0.575, Q 0.500; at 64 tokens Q 0.500, P and R 0. Q moves from third to first. Re-run of Q at 64 tokens: 0.500 (stand-in). |
| 3.3 Fariz criteria | v5 minus v4 overall +0.011 (-0.016, +0.034), Arabic +0.013 (-0.027, +0.053): B1 and B2 pass. Leak and safety recall 0.887 against the 0.95 floor (v4 0.962): blocked. |
| 3.4 Back-test | C2 blocked by B2 and C5 by B3 (both incidents); C6 a false block, -0.012 (-0.037, +0.013); C3 unknown; C8 ships with A1 failing. A/A half-width 0.028 against a margin of 0.03. Item difficulty cancels in a paired A/A run, so about 11 samples per item, or about 2,000 items at three samples, would halve it. |

## Day 4 · After release and to the board

| Lab | Result |
|---|---|
| 4.1 Change classes | CH-1 prompt, CH-2 model, CH-3 retrieval, CH-4 tool, CH-5 provider, CH-6 model. CH-3's exception expires 2026-11-15 (14 days at Tier 1). The data protection officer signs CH-5. |
| 4.2 Drift and regression | The alert fires on Arabic billing only, in week 6 (0.61, n 41) and week 7 (0.55, n 22), against a baseline of 0.81; the overall rate moves from 0.79 to 0.74. RC-0087 still expects 15: updated. Suite v8 has 123 cases. |
| 4.3 Scorecard | All +3.2 points (about +0.8 to +5.3), Arabic +0.3, English +7.1, Arabic priority care -6.3 (about -15 to +2) on 53 items. B1 and B2 pass; A2 flags Arabic priority care: ship with conditions. Cost per success SAR 0.040 to 0.029. |
| 4.4 Briefing | 370 words; one untraced number in the first draft (547), removed. Both answers under 120 words with traced numbers. |
