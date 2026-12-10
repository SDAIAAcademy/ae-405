# Rafid 3.2: release scorecard

**Decision under criteria v2: ship with conditions.** Model Q to Model P, same prompt and retrieval. Tier 1. Owner: the director of customer channels. 600 items, 3 samples each, 100 documents. Intervals: 95%, paired, resampling documents.

| Slice | Items | Change in pass rate | 95% interval |
|---|---|---|---|
| All | 600 | +3.2 points | +0.8 to +5.3 |
| Arabic | 345 | +0.3 points | -2.8 to +3.5 |
| English | 255 | +7.1 points | +4.0 to +10.3 |
| ar/residential | 203 | +2.0 points | -2.3 to +6.1 |
| ar/commercial | 89 | +0.4 points | -5.3 to +6.1 |
| ar/priority_care | 53 | -6.3 points | -15.2 to +2.1 |
| en/residential | 158 | +7.0 points | +2.4 to +11.4 |
| en/commercial | 62 | +7.0 points | +1.6 to +13.2 |
| en/priority_care | 35 | +7.6 points | -2.7 to +19.4 |

Blocking checks: overall and Arabic pass (lower bounds +0.8 and -2.8 points, margins 3 and 4).

Cost per conversation: SAR 0.031 to SAR 0.024. Cost per successful conversation: SAR 0.040 to SAR 0.029.

Residual risk: Arabic priority-care customers may get more wrong answers; the interval runs from -15.2 to +2.1 points, so a drop of more than the 4-point margin cannot be ruled out.

Condition: Arabic priority-care conversations are routed to the current model until 150 more priority-care items in Arabic are evaluated; signed by the system owner and the chief risk officer.

Limits: synthetic items from the tariff book, no voice channel, few priority-care items.
