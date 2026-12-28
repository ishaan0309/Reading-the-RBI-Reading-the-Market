# Week 3 Concepts, in Plain Language

## The question behind every test

**If RBI days were just ordinary days, with no effect at all, how often would we see a result this large or larger by chance?** That probability is the **p-value**. We call a result significant if p < 0.05.

**What a p-value is not:**

- It is **not** the probability that the effect is real, or that "no effect" is true.
- It is **not** the size of the effect. A tiny effect can be significant with lots of data, and a large one can be non-significant with little data.
- "Not significant" does **not** mean "no effect". It may only mean the test was too weak to see it.

## Standardised abnormal return (SAR)

`SAR = AR(0) / sigma`

A 1% move is ordinary in a wild month and unusual in a calm one. Dividing by sigma puts all events on the same scale.

**Do not expect the SAR of ordinary days to have a standard deviation of exactly 1.** Returns have fat tails (rare, very large days), and a sigma measured over the past 120 days lags behind sudden jumps in volatility. Print `placebo["sar"].std()` and you will see it is above 1. This is normal, not a bug.

## Three tests of "the average effect is zero"

- **t-test:** compares the average SAR with its standard error. It can be thrown off by a few extreme days.
- **Bootstrap:** shift the sample so its mean is zero, resample it with replacement many times, and count how often the resampled mean is as extreme as yours. It makes fewer assumptions, but with very small samples it has little to work with.
- **Sign test:** counts positive values and asks whether the split is far from 50:50. It ignores size, so one huge day cannot dominate. It tests the median, not the mean, and wastes information when the effect is large.

Each has strengths and weaknesses. Part A shows which one behaves best on this data.

## False positives and power

- **False-positive rate:** how often a test finds an effect when there is none. At p < 0.05 it should be close to 5%.
- **Power:** how often a test finds an effect that really is there.

Power depends on three things: **the size of the effect, the noise (sigma), and the number of events.** With 63 events you may detect a moderate effect. With 13 cuts or 10 hikes you can only detect a very large one. A "not significant" result from a low-power test tells you very little.

## Placebo days and planted effects

A **placebo day** is an ordinary day, away from any RBI announcement. Pick 63 at random and test them: any "effect" is a false alarm. Then add a fake move (say 0.5%) to each and test again: the share of times you detect it is the power. Brown and Warner used this approach in 1985 to study event-study methods.

**Units matter.** The planted effect is in return units (0.005 = 0.5%), but SAR is in units of sigma. To plant a 0.5% effect in a SAR, add `0.005 / sigma` of that day (or add 0.005 to the AR and then divide by sigma). Adding 0.005 straight to the SAR plants an effect that is far too small to see.

## Direction and size

Cuts and hikes, and good and bad news, can push prices in opposite directions and cancel out. So we also look at **|SAR|**, the size of the move. Its average is not zero on ordinary days, so we compare it with placebo days instead of with zero.

## Confidence intervals

A p-value gives a yes/no verdict. A **confidence interval** gives a range of effect sizes that fit the data. The bootstrap can produce one: resample many times, compute the average each time, and take the middle 95% of those averages. Report the range next to the p-value, since a range that includes both "nothing" and "large" says "we cannot tell".

## The global noise filter

Nifty moves partly because of what the US market did overnight. If we remove that part first, we see the RBI reaction more clearly:

`expected Nifty return = alpha + beta x previous US session's S&P 500 return`

**Which US session? The timing is the trap.**

```
India Tue:  open 9:15 am ........ close 3:30 pm
US    Tue:  opens about 7 pm IST ..... closes about 1:30-2:30 am IST on WEDNESDAY
India Wed:  open 9:15 am ........ close 3:30 pm   <- the US Tuesday session is already over
US    Wed:  opens about 7 pm IST ..... closes about 1:30-2:30 am IST on THURSDAY
```

- The US session dated Tuesday ends **before** India opens on Wednesday. So it belongs with India's Wednesday.
- The US session dated Wednesday ends **after** India's Wednesday close. Using it for India's Wednesday would use information from the future.
- On a Monday in India, the last earlier US session is the Friday one.
- The US closing time in IST moves by an hour with US daylight saving time. Either way it is before India opens.

You will check this with data: the correlation between Nifty and the S&P 500 should be clearly strongest for the **previous** session.

## Multiple testing

Run one test at 5% and you have a 5% chance of a false alarm. Run **m** independent tests and the chance of at least one false alarm is `1 - 0.95^m`:

| Tests | Chance of at least one false alarm |
|---|---|
| 1 | 5% |
| 6 | about 26% |
| 10 | about 40% |
| 20 | about 64% |

This week you test several groups (all, cuts, holds, hikes), three tests each and, if you do the extension, five sectors. A simple fix is **Bonferroni**: with m tests, require p < 0.05 / m. The honest approach is always to **count how many tests you ran** and say so.

## Sector reactions (extension)

For each sector we fit the market model against Nifty, so AR shows the move **beyond the overall market**. We compare |SAR| on RBI days with |SAR| on placebo days.

One limitation to think about: Nifty **contains** the sector. Banks are a large part of Nifty, so if banks react strongly to RBI, Nifty reacts partly too, and the market adjustment removes some of the sector's own reaction.

## Overlap and other news

Placebo days include other big events (the Union Budget, election results, the March 2020 crash). So do RBI days. We cannot remove all other news, so we say so as a limitation.
