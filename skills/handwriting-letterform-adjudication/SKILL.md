---
name: handwriting-letterform-adjudication
description: "Resolve disputed handwriting in any script with examples and rival readings from the same hand."
---

# Build an alphabet from one clerk

Collect the disputed image, its uncropped surroundings, a stable locator and at least two proposed readings. Save an unmarked copy. If the dispute involves a name, hide the family’s preferred spelling.

1. Mark changes of ink, writer or printed form. Separate signatures from the hand filling the table. Look for examples from the same hand, in the same position in a word and next to similar letters.
2. Collect a known example of each candidate from an independently legible word. Include a counterexample that looks similar but spells something else. Save the exact locations. Compare entry and exit strokes, height relative to nearby letters, closed spaces and the baseline.
3. Before opening the target again, state a rule that distinguishes the candidates. Test it against a held-back word. If it fails, explain why and leave the question open.
4. Apply the rule to the disputed mark. Compare the expanded word to the column and grammar. Report what survives if the mark remains unreadable.

**Return** the target, comparison cells, rule, failed controls, literal alternatives and narrowest supported meaning.

**Try it.** Two forms look like the same abbreviation. A different writer signed the lower form. Use that example as context only. Find a same-writer control before deciding the letter.

## Did the comparison actually help?

On [Buki row 108](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town#same-hand), we changed the crop, instructions and examples together. We also chose examples after seeing a candidate answer. The five words make a case for one reading. They cannot separate the effects of those changes. Keep row 108 out of a fresh test.

**Try a smaller experiment.** Pick a different page and one disputed pair of letters. Before seeing the model’s answers, have a reader check at least two clear instances of each letter. Keep those as test cases. Pick *different* words for the comparison strip, the same number per letter, in the same hand and position. Shuffle them and use neutral labels. Set aside genuinely disputed cases with no answer key. Keep the answer key, proposed names, earlier readings and totals away from the reader.

For the least expensive test, hold the crop and question fixed. Change only whether the strip is visible. Use fresh sessions with the same model, version, thinking setting and resolution. Randomize the order. Keep the literal answer or a question mark for each case, even when the result is worse.

| Change | 0 | 1 |
| --- | --- | --- |
| Crop | Target word with its neighbors | Same pixels, target word alone |
| Prompt | Copy the marked letter. Use ? if unsure. | Trace the pen’s entry, turn and exit, then copy the marked letter. Use ? if unsure. |
| Examples | No examples | Same balanced comparison strip |

To test all three factors, run all eight combinations. Keep the target letter marked identically and preserve its scale. Save the exact inputs and answers locally. Record any prior exposure. Never send a private record to a service without permission.

### Score the same cases

[paired.py](paired.py) reads a local tab-separated worksheet. Run `python3 paired.py --demo` here for an **invented** example. Use `python3 paired.py --template > trial.tsv` for a blank sheet, then `python3 paired.py trial.tsv`. The program makes no model calls. It accepts just two conditions if they differ in one factor, or all eight. Use the same conditions for every target.

Each line records `case` (a neutral ID), `key` (checked letter or ?), `crop`, `prompt`, `examples` (each 0 or 1) and `answer` (literal letter or ?). Keep the key in a separate file until every answer is frozen. Enter ? for a reader who abstains. A missing test is different from an abstention. The check rejects incomplete pairs.

Read each output line separately. It holds two factors fixed and changes the third. Count gains, regressions, abstentions and unresolved cases. Eight presentations of one word are still one test word. If clearer words improve but disputed ones just change, leave the latter open. Report results for this hand and these controls.
