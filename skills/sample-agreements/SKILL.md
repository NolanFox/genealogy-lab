---
name: sample-agreements
description: "Decide how many matching transcriptions to reopen. Use for duplicate readings, index comparisons or numerical extraction when checking disagreements alone can miss consequential errors."
---

# When two readers agree, how much should I check?

Two readers might share the same bad assumption. They might both miss a row. Start by counting positions on the original, including added lines and both halves of a spread. Sampling the rows you have will never tell you which rows both readers skipped.

## Try the real example

In an [1808 comparison](../../corpus/comparison-1808/README.md), 271 fields matched a saved index. A later reading questioned seven of those matches. Imagine those seven positions are hidden and you pick 25 different rows at random. How often will you find at least one?

<details>
<summary>See the answer and repeat it in a spreadsheet</summary>

Just under half the time. A check of 25 misses **all seven** 50.38% of the time. Use `=COMBIN(264,25)/COMBIN(271,25)`. With 94 checks the chance of finding at least one first reaches 95%. The exercise treats every questioned field as recognizable on review. It says nothing about whether a particular later reading is correct.

</details>

## Apply it to a different book

1. **Keep the high-stakes fields separate.** Inspect every field that could change a parent, place or generation. Then define the remaining population of agreements. Save a fixed list of their source, page, side, row and column.
2. **Pick a scenario.** How many questionable fields would make you reopen the book? You do not know this count in advance. Try several. A single important discrepancy among 80 fields takes 76 random checks to give a 95% chance of encountering it. That is a good reason to check consequential fields directly.
3. **Select without looking at the answers.** Give each eligible row a random number, paste the numbers as values, sort the entire table and take the first n rows. Save that selection. A reviewer gets the images, headings and positions before seeing either answer. Never silently replace an unreadable row.
4. **Record the outcome.** Give the population, selection rule, selected count, readable count, decisions and next action. Does a shared mistake cluster under one heading or one clerk? Open the relevant run of pages as a separate investigation. Report targeted results apart from the random sample.
5. **State the limits.** The calculation assumes a uniform draw of distinct positions from a fixed set. Selecting whole pages, drawing only easily readable names or changing the sample after seeing results invalidates it. Discovering one discrepancy is a different task from estimating accuracy or finding every discrepancy.

## Use the calculator

[check.py](check.py) needs only Python 3.9 or later. Run this from the repository root. Enter counts only.

```sh
python3 -B skills/sample-agreements/check.py --total 271 --flagged 7 --sample 25 --percent 95
```

The output gives the chance of missing every flagged field and the smallest sample that reaches your target for encountering one. Keep both readings until [the correction review](../review-register-corrections/SKILL.md) is complete.
