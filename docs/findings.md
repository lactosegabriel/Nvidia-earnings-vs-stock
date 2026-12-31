# NVIDIA earnings announcements and stock performance: findings

*Draft, December 2026. Fill in every [bracketed] item before publishing.*

## Summary

Across 48 NVIDIA earnings announcements (February 2015 to November 2026), the day after each report is an unusually large move: about four times as volatile as an ordinary trading day, and positive on average (+2.9% versus the market). Moves tend to continue rather than reverse over the following month. Simple surprise measures (revenue or EPS versus expectations, or versus NVIDIA's own guidance) explain only a small share of the variation, and none is statistically significant at the 5% level with this sample. The day-1 result holds against both the S&P 500 and a semiconductor index; the month-long outperformance does not, so much of it reflects the sector.

## Method

- **Events:** 48 announcement dates, checked against NVIDIA press releases and SEC filings. NVIDIA reports after the close, so the reaction day is the next trading day.
- **Returns:** split- and dividend-adjusted closing prices. Return over *k* days is measured from the last close before the reaction.
- **Abnormal return:** NVDA return minus SPY return over the same days.
- **Surprise measures:**
  - EPS surprise = (actual − consensus) / |consensus|, non-GAAP.
  - Revenue surprise = actual / consensus − 1.
  - Guidance surprise = actual revenue / the midpoint of NVIDIA's prior-quarter outlook − 1.
  - Forward guidance growth = the outlook given in this release / this quarter's revenue − 1.
- **Statistics:** one-sample t-tests, Welch t-tests, and OLS with heteroskedasticity-robust (HC1) standard errors, plus Spearman rank correlations as an outlier-resistant check.
- **Data sources:** actuals and guidance from NVIDIA press releases; EPS consensus from [fill in: source]; revenue consensus from [fill in: sources, e.g. news coverage on each report date].

## Results

### 1. How big is the earnings reaction?

| Window | n | Mean abnormal return | Median | Share positive | p-value |
|---|---|---|---|---|---|
| 1 day | 48 | +2.86% | +1.11% | 52% | 0.029 |
| 5 days | 48 | +3.60% | +2.46% | 58% | 0.042 |
| 20 days | 48 | +4.47% | +2.33% | 54% | 0.049 |

The mean is well above the median, so a handful of large positive moves carry the average. In about half of quarters NVDA did not beat the market the next day. The 20-day result is only just below 0.05 and disappears against a semiconductor benchmark (see Robustness).

### 2. Is the reaction unusual? (Q3)

| | n | Mean | Std. dev. | Mean absolute move |
|---|---|---|---|---|
| Ordinary days | 2,965 | +0.14% | 2.27% | 1.64% |
| Earnings reaction days | 48 | +2.86% | 8.82% | 6.68% |

Earnings days are 3.9 times as volatile and 4.1 times as large in absolute terms. 56% of them exceed the 95th percentile of ordinary-day moves (5% would indicate nothing special). The average earnings-day return is also higher than an ordinary day's (Welch p = 0.038). **This is the most reliable result in the project.**

### 3. Do moves continue or reverse? (Q2)

Regressing the move over days 2 to 20 on the day-1 move (n = 48): slope **0.39** (p = 0.017, R² = 0.12), Spearman ρ = 0.35 (p = 0.016). Each 10 points of day-1 move is associated with about 3.9 further points in the same direction. This is consistent with post-earnings drift. It is suggestive, not conclusive.

### 4. Do surprises explain the reaction? (Q5)

| Measure | n | Slope | p-value | R² | Spearman ρ (p) |
|---|---|---|---|---|---|
| EPS vs. consensus | 41 | 0.119 | 0.111 | 0.050 | 0.16 (0.33) |
| Revenue vs. consensus | 48 | 0.652 | 0.066 | 0.135 | 0.23 (0.11) |
| Revenue vs. NVIDIA guidance | 48 | 0.357 | 0.110 | 0.079 | 0.21 (0.15) |
| Forward guidance growth | 47 | 0.223 | 0.077 | 0.077 | 0.02 (0.87) |
| Revenue surprise + forward guidance together | 47 | n/a | 0.118 / 0.203 | 0.175 | n/a |

Revenue surprise is the strongest single measure: a 5% beat goes with roughly +3.3 points of extra next-day return. No measure is significant at 5%, and together they explain under a fifth of the variation. For forward guidance growth, the rank correlation is near zero while the regression slope is not, which suggests a few observations drive it. Treat it with caution.

### 5. Beats versus misses, and early versus recent years (Q1)

| Group | n | Mean day-1 abnormal return |
|---|---|---|
| Revenue beat vs. consensus | 45 | +3.65% |
| Revenue miss or in line | 3 | −8.99% |
| EPS beat vs. consensus | 38 | +2.14% |
| EPS miss or in line | 3 | +0.72% |
| Before 2023 | 32 | +2.88% |
| 2023 onward | 16 | +2.84% |

NVIDIA beat expectations in nearly every quarter, so there are only three misses per measure. The direction (revenue misses fell, beats rose) matches intuition, but the difference is not statistically reliable (p = 0.15). The average reaction did not differ between the early and recent periods (p = 0.99), although the recent median is slightly negative (−0.6%), again pointing to a few large jumps.

### 6. Call tone (Q4)

[Not completed. Add results here if you collect transcripts and run the tone score, or state that it was left for future work.]

## Robustness

### Dropping influential quarters (S&P 500 benchmark)

Three quarters were set aside as sensitivity checks: August 2023 (the largest revenue beat) and February 2019 and August 2022 (large misses versus guidance that NVIDIA is believed to have warned about beforehand). Removing any or all of them leaves the day-1 average essentially unchanged (+2.9% to +3.0%, p between 0.029 and 0.035). The median falls from +1.1% to about 0.0% once all three are removed: the typical quarter is flat, and large winners create the positive average.

Revenue surprise versus day-1 abnormal return:

| Sample | n | Slope | p-value | R² |
|---|---|---|---|---|
| All events (headline) | 48 | 0.65 | 0.066 | 0.14 |
| Drop August 2023 | 47 | 0.85 | 0.028 | 0.18 |
| Drop the two pre-announced quarters | 46 | 0.71 | 0.069 | 0.14 |
| Drop all three | 45 | 0.95 | 0.025 | 0.20 |

The slope is positive in every version, but whether the result crosses the 5% line depends on whether August 2023 is included. That quarter combined a very large beat with a smaller reaction than the other quarters predict. Dropping each quarter in turn gives slopes from 0.40 to 0.85, and the worst-case p-value is 0.17. The full-sample result is the headline; the other versions are sensitivity checks, not a better estimate. EPS surprise stays weak in every version (p about 0.11).

Continuation (Q2): dropping each quarter in turn leaves the slope between 0.31 and 0.49, close to the full-sample 0.39, so no single quarter drives it. In the worst case, however, the p-value rises to 0.054, just above the 5% line. The direction and size of the effect are stable, but the evidence is suggestive, not conclusive.

### Semiconductor benchmark (SMH instead of SPY)

| | vs. SPY | vs. SMH |
|---|---|---|
| 1-day mean abnormal return | +2.86% (p = 0.029) | +2.53% (p = 0.023) |
| 5-day mean abnormal return | +3.60% (p = 0.042) | +3.24% (p = 0.032) |
| 20-day mean abnormal return | +4.47% (p = 0.049) | +2.31% (p = 0.23) |
| Revenue-surprise slope | 0.65 (p = 0.066) | 0.57 (p = 0.069) |
| Continuation slope (Q2) | 0.39 (p = 0.017) | 0.37 (p = 0.025) |
| Earnings-day volatility ratio (Q3) | 3.9 | 4.5 |
| Earnings days beyond ordinary 95th percentile | 56% | 52% |

The 1-day and 5-day outperformance remains against semiconductors, so the immediate reaction is specific to NVIDIA and not just a sector move. The 20-day advantage largely disappears (+2.3%, p = 0.23, median −0.8%), so the month-long gain mostly reflects the semiconductor sector. The surprise, continuation and volatility results are stable across benchmarks, although the continuation rank correlation is weaker against SMH (ρ = 0.28, p = 0.057).

## Answers to the research questions

**1. Do bigger earnings beats lead to bigger reactions?** Weakly, yes. Revenue surprise has a positive slope in every version of the test (0.65 in the full sample, so a 5% beat goes with roughly +3.3 points of extra next-day return), but it is not significant at 5% (p = 0.066, R² = 0.14). EPS surprise is weaker (p = 0.11, R² = 0.05). Revenue misses averaged −9.0% against +3.65% for beats, but there were only three misses (p = 0.15). The pattern is suggestive, not established.

**2. Does call tone add anything after the beat?** Not tested. No transcripts were collected, so no tone score was computed. This remains an open question.

**3. Why has NVDA seen so few extreme moves (a fall of more than 10%, a rise of more than 20%)?** Among the 48 reactions, exactly one fell by more than 10% and two rose by more than 20% (the counts are the same for raw and abnormal returns). Each was a case where the news was far from what the market expected, either in the quarter's revenue or in the outlook, not just an ordinary beat:

- **November 2016 (+29.8%).** Revenue of about $2.0 billion against roughly $1.69 billion expected: an 18.6% beat versus consensus and 19.3% above NVIDIA's own guidance, with an outlook also above analysts' estimates. Revenue growth was the fastest in about six years, driven by gaming and data center.
- **May 2023 (+24.4%).** A modest revenue beat (+10% versus consensus), but an outlook of about $11 billion for the next quarter, roughly 53% above what analysts expected, as AI demand surged. In this dataset it is the strongest outlook by far (53% above the quarter just reported; the next largest is 18.5%). Bank of America called it the largest guidance raise it had seen.
- **November 2018 (−18.8%).** Revenue of $3.18 billion missed analysts' estimates and NVIDIA's own guidance, and the outlook for the next quarter also fell short of estimates. Management blamed a "crypto hangover" and excess channel inventory. The outlook was 15.1% below the quarter's revenue, the weakest in the dataset (the next weakest is −12.6%). EPS still beat estimates (+7.6%), another example of a beat not protecting the stock.

Extreme moves are rare because NVIDIA usually delivers small, expected beats, which cannot move the price by 20%. It takes a large gap between what was reported or guided and what investors expected. A weak outlook alone is not enough: February 2017 and August 2022 also guided below the latest quarter's revenue, and neither produced a fall near 10%. What matters is the gap to expectations. With only 48 events, three tail outcomes (about 6%) is a small sample, so no tail frequency should be inferred from it.

**4. Can a "good" quarter still produce a negative 1-day return? Why?** Yes, often. Of the 38 quarters that beat EPS expectations, about 20 (53%) underperformed the market the next day. Of 45 revenue beats, about 21 (47%) did, and of 44 beats against NVIDIA's own guidance, about 21 (48%). The median reaction after an EPS beat was about zero (−0.15%). Using the strictest definition, 37 quarters beat EPS consensus, revenue consensus and NVIDIA's own guidance all at once; 19 of them (51%) still underperformed the market the next day, and 17 fell in absolute terms. Most of the declines were small (within about 3 points), but the largest were February 2025 (−6.9% versus the market), August 2024 (−6.4%) and February 2021 (−5.8%), all after beats of roughly 3 to 5% on revenue. NVIDIA beat its own revenue guidance in 44 of the 48 quarters, so a beat is the baseline expectation rather than news. Here "good" means beating the numbers; call tone was not measured. Likely reasons, which this analysis does not test directly: a beat only matters relative to what investors already expect, and expectations often sit above published consensus after a run-up; the outlook for next quarter, margins and product mix can outweigh the quarter just reported (forward-guidance growth carried a comparable but also non-significant weight, slope 0.22, p = 0.077); and the stock also moves with the market and sector that day. The August 2023 quarter, the largest revenue beat in the sample (about 21% above consensus), drew a smaller reaction than the other quarters' pattern predicts, which fits the idea that good news can already be priced in.

**5. Did the quarters with big gains also have big beats versus expectations?** Partly. The ten biggest gainers had a median revenue surprise of 7.1% against 3.8% for the other quarters (7 of the 10 were above the median), a median EPS surprise of 18.5% against 8.3%, and a median beat versus guidance of 9.5% against 4.4%. But the rank correlations between each surprise and the reaction are only 0.16 to 0.23, so the link is loose, and several of the biggest gains came through other routes. May 2016 (+16%) and May 2017 (+18%) were driven by large EPS beats (+48% and +27%) alongside small revenue beats (+3.6% and +1.4%). May 2023 came from an extraordinary outlook rather than a big beat. Outlook growth does not separate gainers in general (median 4.1% for gainers against 5.4% for others, rank correlation 0.02), because only one quarter had a very large outlook. In short: big beats make big gains more likely, but they are neither necessary nor sufficient.

**6. Which reporting quarter typically generates the largest returns, if there is a connection?** No reliable pattern. Average 1-day abnormal returns by reporting quarter (12 events each): May +5.0% (median +2.8%), February +2.5% (median +3.0%), November +2.2% (median −0.8%, only 33% positive) and August +1.8% (median +2.0%). May also has the largest typical move (mean absolute 7.7%), with November (7.3%) and February (6.8%) close behind. A Kruskal-Wallis test finds no difference between the four groups (p = 0.88): with 12 events each, gaps of this size are what chance produces. The May average is lifted by a few large gains: three of the five biggest gains in the sample are May reports (2016, 2017 and 2023). November's average is positive only because of the +30% in 2016; its median is negative.

**7. Does a big day +1 move continue or reverse?** It tends to continue. Against the S&P 500 the later move (days 2 to 20) has slope 0.39 on the day-1 move (p = 0.017, R² = 0.12; Spearman ρ = 0.35, p = 0.016); against semiconductors the slope is 0.37 (p = 0.025) with a weaker rank correlation (ρ = 0.28, p = 0.057). This is consistent with post-earnings drift. Dropping any single quarter keeps the slope between 0.31 and 0.49, but in the worst case the p-value rises to 0.054, so the result is suggestive, not conclusive.

**8. Is the day +1 jump unusual compared with an ordinary day?** Yes, clearly. Earnings-day moves are about 3.9 times as volatile as ordinary days against the S&P 500 (4.5 times against semiconductors), and 52% to 56% of earnings days exceed the 95th percentile of ordinary-day moves, where 5% would indicate nothing special. This holds under every robustness check.

## Data quality notes

Two data-entry errors were found and fixed during the project, and both had visibly distorted results: a guidance value entered as 1,600 instead of 16,000, and one earnings date entered as a Sunday (August 25) instead of the actual August 28, 2024. Both were caught by checking extreme values and weekday patterns. Seven quarters have no EPS consensus and are excluded from the EPS analysis.

## Limitations

- **Small sample.** 48 events, and only three "misses" in each beat-or-miss comparison.
- **Many tests.** Several questions and measures were examined, so a single p-value near 0.05 is weaker evidence than it looks. The questions were chosen after seeing an average-path chart, so the work is exploratory.
- **Influential quarters.** One quarter (August 2023) is an extreme beat and visibly affects the revenue-surprise result (see Robustness).
- **Pre-announced shortfalls.** February 2019 and August 2022 are large misses versus guidance, but NVIDIA is believed to have warned the market earlier, so the earnings-day reaction contains little of that news. [Verify and cite the earlier announcements.]
- **Benchmarks.** Abnormal returns use SPY, with a semiconductor-index (SMH) comparison under Robustness. No other benchmarks or factor models were tried.
- **Correlation, not causation.** Not financial advice.

## Next steps

1. Collect transcripts and test whether call tone adds anything beyond the numbers.
2. Add consensus-based forward guidance (next-quarter outlook versus analyst expectations).
3. Try a factor model (market plus sector) instead of a single benchmark.

## Sources for the extreme-quarter descriptions

- November 2016: Reuters via Investing.com, "Nvidia posts biggest quarterly revenue growth in six years; shares soar" (10 Nov 2016); Motley Fool, "Why NVIDIA Corporation Stock Skyrocketed 29.6% in November" and "NVIDIA Corp. Earnings: A Home Run in the Data Center" (Nov 2016).
- May 2023: Fortune, "The 'jaw dropping' guidance heard around the world" (25 May 2023); Motley Fool, "Nvidia's AI Opportunity Is Shocking Wall Street" (26 May 2023); Fortune, "Nvidia is heading to '$1 trillion and beyond'" (25 May 2023).
- November 2018: Fortune, "Nvidia's Stock Plunges as Much as 19% as 'Crypto Hangover' Weighs on Revenue Growth" (15 Nov 2018); Reuters, "'Crypto hangover' hammers Nvidia's outlook, shares drop 17 percent" (16 Nov 2018); CNBC, "Nvidia nurses crypto hangover as demand for mining chips evaporates" (16 Nov 2018).
- Earnings dates, revenue, EPS and outlooks: NVIDIA press releases and SEC Form 8-K filings.
