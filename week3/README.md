# Week 3: Can We Trust the Test?

## Goal of the week

Week 2 described what happened on RBI policy days. This week you ask whether it is **real or just noise**, and whether your method could even tell the difference.

You will not only run tests. You will **test the tests**: how often do they raise a false alarm, and how small an effect can they detect with only 63 events (and far fewer for cuts and hikes)?

## By the end you can

- explain what a p-value does and does **not** tell you
- show with a simulation that your test raises about 5% false alarms on ordinary days
- say how small an effect your method could detect with 63, 40, 13 and 10 events
- explain why the **previous** US session, not the same-date one, goes into the noise filter
- write an honest conclusion when the answer is "we cannot tell"

## Time needed

| Path | What | Time |
|---|---|---|
| **Core** | Learn, Parts A, B, C, D | about **6 hours** |
| **Extension (optional)** | Part E: sector comparison | about 2.5 hours |

Everyone completes the core. Do the extension if you have time and want the extra challenge.

| Step | What to do | Time |
|---|---|---|
| Learn | Read `concepts.md` and `resources.md` | 45 min |
| Part A | False alarms on placebo days | 1 h 15 min |
| Part B | Planted effects, power curves and power by group size | 1 h 30 min |
| Part C | The real RBI days | 45 min |
| Part D | Global noise filter | 2 h |
| Part E (extension) | Who cares most about RBI? | 2 h 30 min |

## Order of work

1. Get the new material: `git pull upstream main` (see `../HOW_TO_WORK_AND_SUBMIT.md`).
2. Read `concepts.md`.
3. Copy the notebook into your own folder:
   `my_work/week3/Week3_YourName.ipynb` (never edit the mentors' copy).
4. Open your copy in Colab and run the setup cells.
5. Complete the **TODO** cells in order. Part D reuses your code from Parts A and B.
6. Use the **self-checks** in the notebook. They tell you early if something is wrong.
7. Check `faq.md` if you get stuck.
8. Save, push and submit as described in `submission_guidelines.md`.

## Check yourself: what you should roughly see

| After | You should see |
|---|---|
| Part A | False-positive rates **roughly 2.5% to 7.5%**. Pure simulation noise is about ±1.4% around 5%, so values far outside this range mean a bug. |
| Part B | The curve at effect 0 equals your false-positive rate. Power rises with effect size and is close to 100% at a 1% effect. |
| Part B2 | Power falls sharply as the group gets smaller. |
| Part C | Group sizes are shown next to every result. |
| Part D | Sigma falls **modestly**. Rule of thumb: a drop of more than about 20%, or power that more than doubles, is a warning sign of look-ahead. |

These are guides, not answers. If your numbers are different, check your code first, then ask.

## What a good result looks like

Reporting "we cannot tell, and here is why" is a good finding, as long as you can show **how small an effect your test could have found**. A confident conclusion from a test that could not have detected anything is not.

## Deliverable

Your completed notebook at `my_work/week3/Week3_YourName.ipynb` in **your own repo**, with the written answers inside it. Submit the repo link as described in `submission_guidelines.md`.

**Deadline:** `2 jan 2027,11:59 pm`

## What comes next

Week 4: we read the RBI's own statements and score their tone, then ask whether *tone* explains the market's reaction.

## Files in this folder

- `concepts.md`: the ideas in plain language
- `resources.md`: what to read
- `assignment.md`: the task, written questions and checklist
- `faq.md`: common problems and fixes
- `submission_guidelines.md`: how to submit
- `announcement.md`: Week 3 message
- `week3_notebook.ipynb`: starter code and your tasks
- `data/`: backup prices and the script that creates them (see `data/README.md`)
