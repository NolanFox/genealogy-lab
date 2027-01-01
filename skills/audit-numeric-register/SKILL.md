---
name: audit-numeric-register
description: "Use when reading a tax roll, census or ledger. Test a transcription against row calculations and independently written totals, and keep the original reading visible."
---

# Find the few cells worth reading again

Start with the units, headings and page boundaries. Did the clerk give a subtotal, a carried amount or a final total? Does a cross mean zero, ditto, not applicable or cancelled? Record uncertain cells separately. In a Russian Empire tax roll, keep rubles and kopecks as written and use integer kopecks for arithmetic. In a census, first check which people each total includes.

1. Copy the written totals **before** summing your table. Preserve the literal reading and the image location. Keep a second column for the numeric value. Leave an unknown blank and mark that subtotal incomplete.
2. Add across each line, then down each column. List the differences, including their signs. A positive difference across a row means the written total exceeds the sum of the parts.
3. For a failing row, state which cells have independent support. Try changing one of the others at a time. A change must explain both the row and the column. If nothing fits, test the footing, the units and omitted rows before making more changes.
4. Challenge the solution. Allow two changes on a line and try moving one unit between columns on two different rows. Show whether the margins still balance.
5. Return the original, proposed reading, basis, strongest rival, still-unreadable fields and the image that could decide. Do not infer that the money was paid or that a person on two lines is the same.

## Could another row work?

On a [real Buki page](../../corpus/comparison-1893/README.md), one count was five short and another five over. A rule allowing one household to change leaves six solutions with nonnegative counts. Require every new count to be positive and two still work. Write down the constraint and count all the alternatives before calling a solution unique. Ask another reader to cover the totals, keep the row number in view, then match each digit to a nearby example in the same hand. Record separately what the page says and which corrections would balance.

## Try it in a minute

Here is an invented example. The original has three lines. All amounts are in kopecks. Treat the first charge and the footer as fixed for this exercise.

| Line | First charge | Second charge | Expenses | Written total |
| --- | ---: | ---: | ---: | ---: |
| A | 30 | 3 | 4 | 64 |
| B | 50 | 50 | 5 | 110 |
| C | 20 | 20 | 4 | 42 |
| Written footer | 100 | 100 | 11 | 211 |

<details>
<summary>Which digits would you enlarge first?</summary>

I’d enlarge the **3** in A, **110** in B and **4** in C. The row differences are +27, +5 and −2. The columns need +27 in the second charge, −2 in expenses and −5 in the total. If only one cell can change in each line, A becomes 30 in the second charge, B becomes 105 in the total and C becomes 2 in expenses.

Now try a second solution. After those changes, move one kopeck from the second charge into expenses at A and move one back at B. All totals still work. The first solution is the only one under a rule we chose. The handwriting can still prove us wrong.

</details>

[Run the 27 possibilities](check.py) with `python3 -B check.py` in this folder. To apply the method to names, [compare two readings by position](../matched-pass-replay/SKILL.md). A correct total can coexist with an incorrect name on every line.
