# What would a disagreement-only review miss?

Run `python3 -B check.py` alongside `positions.csv` with Python 3.9 or later. No downloads or accounts are needed. The checker recounts the table, tests the amendment rules and verifies the file fingerprint.

To check by hand, filter for `first = exact`. Of those 271 positions, `later_revised` shows 264 exact, six uncertain and one different. Reviewing the other 111 positions would have covered 31 of 38 later questions and missed seven.

## Reading the table

Each status compares a transcribed age and sex field with the same saved index field. An identical string is `exact`. Otherwise a reading with a bracketed uncertainty is `uncertain`, even if none of the alternatives matches. Other disagreements are `different`.

- `first` records the original comparison.
- `reviewed` carries forward the 271 agreements and incorporates review of the remaining 111.
- `later_initial` uses the later transcription before amendments.
- `saved_table` includes eight amendments and omits seven, as marked by `amendment`.
- `later_revised` applies all 15. Only five changed the transcribed field (`value_changed = yes`). Four changed its status.

## Alignment and limits

The earlier set had 394 positions. Twelve lacked a match. The later set had 395 positions. Twelve lacked index values and one additional candidate fell outside the original set. We paired the shared 382 by index group and one-based position in recorded order, checking household number and index field agreement. We excluded alternatives mentioned only in notes.

We counted identical status combinations, discarded source order and assigned fresh row numbers. Some combinations are unique. The table lets readers reproduce the arithmetic. It cannot verify source readings or alignment independently. These comparisons were not blind. An index agreement can still be wrong, and a later question does not establish an error.
