# Try the translation experiment

Start with [four handwritten numbers](../corpus/comparison-1875/README.md). Which digit would you check if the models saw 5742 and 5142? Both readers put a 4 in the third position. Inspect the other nines in the same hand and the neighboring serial numbers. I favor 5192. My earlier notes already had that number, so this was a check with prior knowledge. A vote on the third digit would have retained the 4.

## One page before a whole town

1. **Choose an image.** Keep the complete opening with headings and the facing page. A crop can make a letter clearer and conceal which column it belongs to. Start a [place and source ledger](../skills/locality-corpus-bootstrap/SKILL.md) and give the page a stable ID.
2. **Open two fresh conversations.** Give each reader the same permitted images. Keep back names you expect, index text, previous attempts and the tree. Use the [full prompt](../skills/translate-source/SKILL.md) or the shorter one below. Save both answers before showing either reader the other one. Record if your model already saw the evidence.
3. **Line up fields.** Copy [the blank table](blank.tsv) for each reader. One row per field. Match book, opening, side, row and column before comparing names. Preserve literal script, translation and identity as separate decisions. When languages run in parallel, [check the event and the offsets](../skills/translate-parallel-registers/SKILL.md).
4. **Ask what would change.** Check [same-hand examples](../skills/handwriting-letterform-adjudication/SKILL.md), similar and easily confused letters, labels, sums, corrections and crossed-out rows. Compare the index last. Check agreements as well as difficult disagreements. [Try the household exercise](../corpus/README.md#the-two-returns) and [repeat the comparison](../skills/matched-pass-replay/SKILL.md).
5. **Stop or expand.** A hard word earns another pass if a different reading changes the next search, the relationship or the date. I spent too long chasing abbreviations that did none of those things. Keep the image reference and an open reading. Go to the next family or a different kind of record. Test a recurrent mistake [before changing similar rows](../skills/correction-pattern-transfer/SKILL.md).

> Copy the headings, then read the row between its neighbors. Keep the original spelling. Translate each field. Where you are unsure, give two readings, show me a comparison in the same clerk’s hand and tell me what would distinguish them. Mark blank, crossed out, outside the crop and unreadable separately.

## What I could check

Run these from the repository root. Python 3.9 or later is sufficient. No credentials, downloads or model calls.

```sh
python3 translation/replay.py
python3 translation/replay.py --unlink-visitor
python3 translation/replay.py --withdraw C35
python3 translation/replay.py --case fannie
python3 -B translation/test_replay.py
```

Seven of 38 later questions were outside a review restricted to initial differences. This is a comparison of transcription and index fields. It measures how a review rule performs on those rows. The four-page model comparison had different context windows and a reader judging its own output. Neither result ranks models. See [1808](../corpus/comparison-1808/README.md) and [1875](../corpus/comparison-1875/README.md).

The visitor example shows why I keep the link between two people separate from the ink. Remove the link and the search recommendation goes away. Both place readings survive. Withdraw C35 instead and only the visitor’s marital status disappears. The American voyage survives both changes. These are explicit rules you can inspect in the script, not an automated matching score.

## Follow the record overseas

[36 observations in ten groups](records.tsv) come from five family stories already published with source notes. They extend the regional exercises into British and Canadian passenger records, a marriage in Cuba reported in US papers, and American sources. The table gives my summaries, limitations and links to the stories. Some source images require an account. Several fields can come from one document. The year can be an event reported later, as in C22. Story summaries and new readings of the same source give no extra votes.

Try [connecting two sides of a voyage](crossings.md), then read C12 through C17. A family appears to live together if you stop at a petition. The next image changes how to read the ditto marks. For a fresh case, track which IDs support a claim and explicitly withdraw only the conclusions that depend on a changed field.

The [regional catalog](../corpus/catalog.tsv) is a finding aid. The [selected original-language readings](../corpus/readings.tsv) and this table provide worked examples. This release omits the complete underlying collection, provider indexes, private images and working files. Share your own locators, observations and unresolved questions only where allowed.
