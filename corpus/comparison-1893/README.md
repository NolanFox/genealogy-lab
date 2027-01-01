# The page adds up. Which household changed?

[Illustrated chapter](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town#audit) · [Earlier names](first-pass.tsv) · [Counts](counts.tsv) · [Clerk’s figures](subtotals.tsv) · [Offline puzzle](../search.html)

**Start with the handwriting.** Before looking at the figures below, open [page 12](<https://commons.wikimedia.org/w/index.php?title=File:ДАКО_1-129-619._1893._Об_отпуске_денег_из_остатков_Букского_коробочного_сбора_на_пособие_нуждающимся_евреям_м._Буки.pdf&page=12>), choose the 1,920-pixel view and cover the last line. On the left, follow 196 and 201 across from the margin. Write down the first two marks after each name. Find a 1 and a 2 in row 200 for comparison. If the image opens on the cover, select page 12 of 21.

A clerk counted **158 people** on this half-page of the Buki relief list. The first AI transcription also sums to 158. Compare the two columns separately.

| Rows 193–219 | Male | Female | Combined |
| --- | ---: | ---: | ---: |
| Sum of the first reading | 71 | 87 | 158 |
| Clerk’s subtotal | 76 | 82 | 158 |
| Change needed | +5 | −5 | 0 |

**Try it in a spreadsheet.** Open [the two readings](counts.tsv), filter to PDF 12 and side L, then hide the two review columns. Suppose exactly one household was misread. Which row could absorb the entire change without either count going below zero? Filter to `first_f` of five or more. Then show the review columns.

<details>
<summary>See all six possibilities</summary>

Rows 194, 195, 196, 201, 212 and 217 all work. Even if you require both counts to stay positive, two solutions remain.

| Row | First | Possible replacement | People either way |
| --- | --- | --- | ---: |
| 196 | 2 / 6 | 7 / 1 | 8 |
| 201 | 1 / 7 | 6 / 2 | 8 |

The reread changed **201**. I read 2 / 6 on 196 and 6 / 2 on 201. Look for the long rising stroke on the 6 in opposite columns. My January 1 check came after I knew the two candidates. Changing 196 instead is a mathematical counterexample. Nobody submitted 7 / 1 as a reading of the handwriting. Both choices restore both columns and preserve every household’s headcount. To choose between them, go back to the scan.

</details>

**Try all six.** On a computer, open [search.html](../search.html) on GitHub, choose **Download raw file** and open the file in a browser. Choose **Try the puzzle**. Each button changes just one household. Only the external scan and research links need internet access.

## Search an old note

My notes used to say **Srul Yankelev Gukaylo**. Now I read **Borukh**. If I overwrite the old answer, a search copied from my notes can fail. If I turn both answers into aliases, someone could easily infer that this man used two names.

I kept the [original English name strings](first-pass.tsv) and the [later draft in Russian](../relief-1893/buki.tsv) at the same 260 addresses. Try **A name I withdrew** in the combined search. Search for `Srul Borukh Gukaylo` next. You get the same [row 108](../relief-1893/buki.tsv#L109), this time with a warning. Neither full reading contains both given names.

I replayed all 260 earlier strings, including the awkward spellings, with the same search rules. I scored a hit only if the result included the original position.

| Search fields | Earlier queries that returned their row |
| --- | ---: |
| Current draft alone | 61 / 260 |
| Draft and selected alternatives, as in the December search | 63 / 260 |
| Also keep every first reading | 260 / 260 |

The last result is deliberate. It tests whether the index preserves its own history. Using the exact strings I indexed makes this a check on retrieval, with no estimate of handwriting accuracy or performance on unseen queries. Changes in language and transliteration alone account for some misses. The search uses case-insensitive substrings, a Latin rendering and simple spelling substitutions. Every query term must match somewhere in the entry. A warning marks terms that would have to come from separate readings.

**One search returned a second row.** Try `Meer Meerovich Medzhibovskiy`. [Row 69](../relief-1893/buki.tsv#L70) starts with Meer. [Row 123](../relief-1893/buki.tsv#L124) starts with Avrum. In the second result the single patronymic *Meerovich* satisfies both *Meer* and *Meerovich*. The search keeps this lead visible and warns when each term cannot be assigned to a separate word within one full Buki draft. You can try this with your own surname by swapping the order of the terms.

From the repository root, `node corpus/test-search.cjs` runs the [query comparison](../test-search.cjs) against all 1,926 positions. No packages or API keys are needed. Use Node 18 or later.

## Reproduce the comparison

From this folder in a complete copy of the repository, run Python 3.9 or later. The code uses only the standard library. It works offline.

```sh
python3 -B check.py
python3 -B test_check.py
```

[The script](check.py) groups the 260 positions by PDF page and side, adds the counts, then compares each result with [the clerk’s figures](subtotals.tsv). [The tests](test_check.py) try a duplicate, a swap, a fabricated subtotal and a missing distinction between page sides. They also verify that all six hypothetical replacements balance.

| Check | First reading | After review |
| --- | ---: | ---: |
| Page sides where the combined count matches | 10 of 11 | 11 of 11 |
| Page sides where both columns match | 9 of 11 | 11 of 11 |
| All 260 rows, male / female | 683 / 724 | 693 / 719 |

Only the count pairs at rows 1 and 201 changed. On page 7 right, row 1 went from 1 / 2 to 6 / 2. The left side of page 10 has a clipped subtotal. Its entries sum to 65 / 78, which also follows by subtraction from the grand total. We exclude it from both sets of eleven comparisons. The grand total includes every row.

## Try the same address in another town

The Buki numbers 1 through 260 each occur once. In the [Ladyzhinka table](../relief-1893/ladyzhinka.tsv), the same numbering rule would collapse 189 entries into 111. Adding the list letter gives 188. On [PDF 22](<https://commons.wikimedia.org/w/index.php?title=File:ДАКО_1-129-656._1893._Об_отпуске_1000_руб_из_остатков_Ладыжинского_коробочного_сбора_на_пособие_бедным_евреям_со_списками.pdf&page=22>), list B has a row 71 on **each side**. The key `(pdf, side, list, row)` preserves all 189 within this file. Include the archive reference when combining files. These counts measure distinct positions. One person might appear at several positions.

## Which change helped?

The name comparison in the article changed the image, instructions and examples at once. [Try a controlled comparison](../../skills/handwriting-letterform-adjudication/SKILL.md#did-the-comparison-actually-help) on a new page. A small offline program scores matched cases. It keeps gains, losses and changes to unverified letters separate.

## Sources and limits

- The State Archive of Kyiv Oblast holds the 1893 relief lists for [Buki, DAKO 1/129/619](<https://uk.wikisource.org/wiki/Архів:ДАКО/1/129/619>) and [Ladyzhinka, DAKO 1/129/656](<https://uk.wikisource.org/wiki/Архів:ДАКО/1/129/656>). They record requests for relief. They do not establish receipt or cover every resident.
- In `counts.tsv`, use `id` to join the [Buki name table](../relief-1893/buki.tsv). PDF pages 7–13 include the cover in the numbering. L and R indicate the left and right halves of the open book. The `row` column follows the written number. M and F follow the two headings. Row 248’s dash in the first male column and the reread’s nil mark are counted as zero.
- `first-pass.tsv` preserves just the model’s English name field with formatting removed. Brackets, proposed variants and titles belong to that draft. Use it only to retrieve the corresponding row. A suggestion in this column can be wrong.
- The `first` pair comes from Gemini 3.1 Pro with extended thinking, working page by page in July 2026 with prior family context. The `review` pair comes from Claude Opus rereading the images with the earlier work and totals visible. The subtotal table records the October review of the clerk’s written figures. Its final row gives the whole-list total on page 13 left.
- These files replay two saved readings. The arithmetic measures consistency. The reviewer had access to the answers, and different errors can cancel. Neither the balances nor the row identifiers tell us whether a name was read correctly. [Row 108](../relief-1893/buki.tsv#L109) kept 3 / 9 even as the proposed given name changed. [See the handwriting and workflow](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town).
