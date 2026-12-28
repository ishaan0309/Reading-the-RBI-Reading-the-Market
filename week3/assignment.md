# Week 3 Assignment

Work in your copy: `my_work/week3/Week3_YourName.ipynb`. Parts A to D are the **core**. Part E is an **optional extension**.

## Tasks

**A. False alarms.** Draw 63 placebo days 1,000 times. For the t-test, bootstrap and sign test, report the share of draws with p < 0.05. Which test is furthest from 5%, and why might that be? Also print the mean and standard deviation of the placebo SAR and explain why the standard deviation is not 1.

**B. Planted effects.** Add each of these to the day 0 return of every sampled day: 0, 0.05%, 0.1%, 0.15%, 0.2%, 0.25%, 0.3%, 0.4%, 0.5%, 0.75%, 1%. Plot effect size against detection rate, one line per test. Mark 5% and 80% on the plot.

**B2. Power by group size.** For the t-test and a planted effect of 0.5%, report the power when the sample has 63, 40, 13 and 10 days. These are the sizes of all events, holds, cuts and hikes.

**C. Real RBI days.** Apply the three tests to all events, then to cuts, holds and hikes. Compare the average |SAR| on RBI days with placebo days. Show the group sizes.

**D. Global noise filter.**
1. Check the timing: compute the correlation between Nifty returns and S&P 500 returns shifted by -1, 0 and +1 days. Which alignment is strongest, and why?
2. Add the previous US session's S&P 500 return to the Nifty model. Compare sigma, the power curve and the RBI-day results with the old model.

**E. Who cares most about RBI? (optional extension)** First write down your predicted ranking of Bank, Auto, Realty, IT and FMCG. Then measure each sector's average |SAR| on RBI days and compare it with placebo days.

## Written answers (2 to 4 sentences each, in the notebook)

1. Which test do you trust most, and why?
2. What is the smallest effect you could detect at least 80% of the time with 63 events? What about with 13?
3. For cuts, holds and hikes, what can you **not** conclude?
4. Did the global filter help? Use numbers.
5. You tested several groups (and, if you did Part E, sectors). Why does that matter for p-values, and how many tests did you run in total?
6. Name one reason your RBI-day result could be wrong even if all the tests behaved perfectly.
7. *(Extension)* Which sectors reacted most? Were you right? Nifty contains the sector, so how might that affect the result?

## Checklist

- [ ] Notebook runs top to bottom without errors (*Restart and run all*)
- [ ] Your work is in `my_work/week3/` in **your own repo**, and the repo link opens without logging in
- [ ] The self-check cells pass
- [ ] Placebo days are at least 6 trading days from every RBI day
- [ ] US returns come from a date strictly before the Indian date
- [ ] Random seeds are set, so a re-run gives the same numbers
- [ ] Plots have titles, axis labels and legends
- [ ] Group sizes are shown next to results
- [ ] Your sector prediction (if you do Part E) is written before the results
- [ ] All written answers are in your own words

## How this is reviewed

| Area | Weight |
|---|---|
| Code is correct and self-checks pass | 35% |
| Interpretation and written answers (honest about what the data can and cannot show) | 40% |
| Plots and clarity | 15% |
| Counting the tests you ran and stating limitations | 10% |

A clear "we cannot tell, and here is why" earns full marks if the reasoning is right.
