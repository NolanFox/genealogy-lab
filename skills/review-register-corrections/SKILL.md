---
name: review-register-corrections
description: Check what changes in a family history when a single field on an old register is read differently. Use on a transcription, corrected index or disputed relative.
---

# Review a register correction

Start with a narrow question. If the relationship word changes, which sentences in the family story should a reader no longer trust?

## Before revealing the index

1. Work on a private, permitted copy. Assign the page, household and row stable labels. Record the archive reference and which copy you inspected. Identify the record creator, the date on the document and when the event occurred.
2. Read the headers, a row above and a row below. Follow any shared heading across the page. Record the words and position of each age, sex, relationship and name separately. Keep unreadable characters visible. Never infer a name just to complete a row.
3. Save the first reading before showing the index or family tree. If the reader already saw them, label that exposure. Select a sample of apparent agreements to revisit along with disagreements. Freeze the sample before reviewing outcomes.

## After revealing the index

Build a small table with one row per field. Include the previous reading, new reading, index literal, source group, competing interpretation, decision, evidence and downstream claim IDs. Preserve the old row. An index and the page it copied belong to the same source group. Another translation is a second opinion on that page.

- A clear heading can support a relationship while the name remains open. Where the evidence cannot decide, leave the selected field blank and mark it HOLD.
- Check for a second person with the same given name and for an apparent match born in the wrong generation. Compare the jurisdiction on the event date. Separate residence, registration and birthplace.
- Mark every dependent relationship, inference and sentence for review, following the links until no new item is affected. Leave independent fields and prose alone. Never change the live tree automatically.
- Compare the same fields and positions on every pass. Report the denominator, agreements gained and lost, unresolved fields, omitted rows and prior exposure. Only score accuracy against an independent adjudication.

## Quick test

Run `python3 -B replay.py` from the exercise folder at the project root. Everything in the example is invented. Before reading its output, predict which rows should change when the relationship word changes from daughter to ward.

The relationship, the family claim and its sentence need review. The age-only sentence stays put. The name is still unresolved. The old sentence remains available so a reader can inspect the decision. The script only demonstrates change tracking. It cannot read handwriting or decide parentage.

## Return

Give the reader the source locator, a before-and-after table, the smallest supported change, the strongest counterexample, what remains unknown and the next record that could decide it. Keep private evidence out of any example intended for release.
