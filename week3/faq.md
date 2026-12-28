# Week 3 FAQ

**1. My bootstrap is very slow.**
Draw all resamples at once: `rng.choice(x, size=(1000, len(x)))`, then `.mean(axis=1)`. A Python loop over 1,000 resamples inside 1,000 simulations is much slower.

**2. My false-positive rate is not exactly 5%.**
It is a simulation, so some wobble is normal. With 1,000 draws, about 3.6% to 6.4% is consistent with 5%. All draws also come from the same pool of days, and fat tails can push the t-test a little below 5%. Far outside 2.5% to 7.5% means look for a bug.

**3. How do I plant an effect?**
The effect is in return units (0.005 = 0.5%). Since SAR = AR / sigma, add `effect / sigma` to each sampled SAR (or add the effect to the AR and divide by sigma). Do not add 0.005 directly to the SAR.

**4. `merge_asof` gives an error about sorting or types.**
Both date columns must be sorted and have the same datetime type. Use `allow_exact_matches=False` so that the match is strictly earlier.

**5. The US market was closed. Which return do I use?**
`merge_asof` takes the last earlier session, so one US return can be used twice. When India is shut, some US sessions are skipped. Mention both as limitations.

**6. A download is empty, fails, or a ticker has large gaps.**
Retry once. The notebook falls back to `data/close_prices.csv` automatically for the tickers listed in `data/README.md`. If a ticker is not in the backup file, tell your mentor, and report the date range you used.

**7. `build_pools` complains or gives odd results when I pass a sector.**
`y` and `x` must have identical dates. Use the `align(y, x)` helper from the notebook before calling `build_pools`.

**8. My placebo SAR has a standard deviation above 1. Is that a bug?**
No. See `concepts.md`: fat tails, and a sigma that lags behind volatility changes.

**9. Where do I save the notebook?**
In **your own repo**, at `my_work/week3/Week3_YourName.ipynb`. In Colab, use *File > Save a copy in GitHub*, choose your repo, and set the path to that file. See `../HOW_TO_WORK_AND_SUBMIT.md`.

## Common mistakes

- Adding the effect to the SAR instead of to the return (see 3)
- Using the same-date US return instead of the previous session
- Bootstrapping without centring the sample first (then you test whether the mean differs from the sample's own mean, which proves nothing)
- Passing a `y` and `x` with different dates
- Picking placebo days too close to RBI days
- Forgetting that `rng` is shared: re-seed (`rng = np.random.default_rng(42)`) at the top of each results cell so that a re-run gives the same numbers
- Writing "no effect" when the honest statement is "no effect that our test could detect"
