# Genealogy Lab

**Translate a handwritten record. Check it against the page. Follow the evidence into a family history.**

I'm building this library as I research Jewish families in Eastern Europe and the Mediterranean. My main interest is what it takes to get a reliable translation from a photograph of a record. The same problem keeps coming up in DNA research, town indexes and family stories. How can another person check what I think I found?

## Could you fix the wrong household and still get a perfect total?

[**Try the 158-person puzzle**](corpus/comparison-1893/README.md) · Buki, 1893. One clerk, 27 households and six ways to make the numbers work. Open the scan and try the two lines yourself. No code required.

[**Read the illustrated chapter**](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town) · [Compare 260 first readings with the revised index](corpus/comparison-1893/README.md#search-an-old-note) · [Get all 17 tables by file](corpus/manifest.json) · [For AI tools](llms.txt)

**[See the workflow and try four checks](field-guide.md)** · [One-page diagram](process.svg) · [What to try after your first AI translation](reading-list.md)

[Browse all 44 skills](skills/README.md) · [Explore the corpus](corpus/README.md) · [Try a translation](corpus/readings.tsv) · [See what changed](CHANGES.md)

**[Search 1,926 entries together](corpus/search.html)** · Choose **Download raw file**, then open the saved HTML file in a browser. Open **Try the puzzle** or choose **A name I withdrew** and compare the handwriting on the linked pages. Search runs offline. [Browse without downloading](corpus/README.md).

**[Buki synagogue and prayer houses](corpus/buki-synagogue/README.md)** · [Browse 1,097 name entries](corpus/buki-synagogue/surnames.md) · Try a name in Cyrillic, Latin or Hebrew script.

[Why a 1903 report can’t tell me he was alive in 1903](corpus/buki-synagogue/README.md#was-he-alive-in-1903) · Try the five-date puzzle.

**[Browse relief surnames A–Z](corpus/relief-1893/surnames.md)** · **[Search 829 entries in the 1893 relief lists](corpus/relief-1893/README.md)** · [Buki](corpus/relief-1893/buki.tsv) · [Ladyzhinka](corpus/relief-1893/ladyzhinka.tsv) · [Talne](corpus/relief-1893/talne.tsv)

**[Find your town](corpus/places.md)** · [Buki](corpus/places.md#buki) · [Justingrad](corpus/places.md#justingrad) · [Uman](corpus/places.md#uman) · [Talne](corpus/places.md#talne) · [Sokolovka](corpus/places.md#sokolovka) · [Minsk](corpus/places.md#minsk)

Try translating **хлѣба** twice. In [Justingrad’s petition](corpus/places.md#justingrad), families describe a Sabbath without **bread**. In [a census occupation](corpus/places.md#zelenyi-rog), Скупщикъ хлѣба means a buyer of **grain**. The handwriting is only half the problem.

## More exercises

**[Try two pages from your town](town/README.md)** · Compare two readings by position. Try both spellings in a catalog. Take away a proposed match and see which facts you lose. The sample is fictional. You can run it on your own transcriptions offline.

**[The digit two AIs agreed on](chapter-one.md)** · Try a four-minute handwriting puzzle, reveal the evidence and take the prompt to your own records. No installation or family tree needed.

**[Follow a household across the Atlantic](translation/crossings.md)** · [Download a blank field table](translation/blank.tsv) · [Try the translation walkthrough](translation/README.md)

## Start with one page

Pick a record you care about. Open the [translation skill](skills/translate-source/SKILL.md) and follow it yourself, or give the instructions and a permitted image to a reader or an AI tool you trust. No special software is required to read a skill. Keep the proposed names and your family tree out of the first pass.

> Read the heading, the full row and the rows on either side. Copy the marks before translating. Show an example of the same letter and one plausible rival in this clerk’s hand. Preserve anything you cannot resolve.

In the [1897 Podibna census](<https://uk.wikisource.org/wiki/Архів:ДАКО/384/12/393>), look for sheet 8 of Form Б. In the fourth row a tiny mark in column 5 looks ambiguous. Two rows up, the relationship column identifies a wife. Her marital-status cell gives us a comparison in the same handwriting. That makes **з.**, married, a stronger reading. You can [check the comparison and cover counts](corpus/README.md#the-two-returns) yourself.

[Archival.name](https://archival.name/) made it possible to find [this household](https://archival.name/r/R97-B2982-85). Search indexes and community digitization projects are what make a second look possible.

## What are you trying to do?

| I have… | Start here | Then check |
| --- | --- | --- |
| One word I can’t read | [Build the clerk’s alphabet](skills/handwriting-letterform-adjudication/SKILL.md) | [Does the correction travel?](skills/correction-pattern-transfer/SKILL.md) |
| Russian and Hebrew entries that don’t line up | [Compare parallel registers](skills/translate-parallel-registers/SKILL.md) | [Date and calendar](skills/historical-date-context/SKILL.md) |
| An ancestor missing from an index | [Compare a whole town](skills/index-gap-crosswalk/SKILL.md) | [Rebuild households](skills/town-community-reconstruction/SKILL.md) |
| An AI translation I want to test | [Compare readers](skills/model-harness-calibration/SKILL.md) | [Measure what changed](skills/matched-pass-replay/SKILL.md) |
| DNA matches with several possible relationships | [Shared matches](skills/dna-shared-match-discovery/SKILL.md) | [Endogamy](skills/dna-endogamy-forensics/SKILL.md) |
| A proposed father-to-son line | [Interpret Y-DNA](skills/interpret-paternal-evidence/SKILL.md) | [Check each link](skills/gedcom-first-topology/SKILL.md) |
| A story I want to tell | [Oral testimony](skills/oral-history-testimony/SKILL.md) | [Audit the story](skills/family-story-evidence/SKILL.md) |

## The corpus

[43 fields from actual records](corpus/fields.tsv) preserve the original script, a Latin reading, English, doubts and a route back to the page. [36 cross-border observations](translation/records.tsv) show how to investigate ten questions. [149 selected references for the 1897 Uman district census](corpus/uman-1897.tsv) include three different groups called Antonivka. The [place index](corpus/places.md) brings the regional records together.

Start with a [catalog of 314 research entries](corpus/catalog.tsv), a [finding list of 173 distinct references](finding-list.tsv), or [seven volumes with links to 1,842 digital pages](volumes.tsv). The sets overlap. We have published [selected field readings](corpus/readings.tsv), with original script, transliteration, interpretation and a way to check each one. The catalog covers one regional source register. Most underlying transcriptions remain outside this release.

A source page, an index entry and three translations of the page still describe one source. The [offline exercise](exercise/README.md) shows what to reopen when a relationship changes. From this directory run `python3 -B exercise/replay.py`. The script works on invented records.

## Check the three comparisons

- [1893 · What can a subtotal prove?](corpus/comparison-1893/README.md) Recalculate 11 page sides, see which two households changed, and search the earlier names without adding a second household.
- [1808 · What slips past a disagreement-only review?](corpus/comparison-1808/README.md) Recount 382 positions across five stages. Seven of the initial agreements raised questions in a later reading.
- [1875 · Could both readers be wrong?](corpus/comparison-1875/README.md) Try a serial number, a name and an issuing office against the archive images. Examine all 184 field categories and see which 65 received a verdict.

Run `python3 -B check.py` in this directory with Python 3.9 or later to check the package offline. Run `node corpus/test-search.cjs` to replay 260 old queries against the full index. The comparisons reproduce the arithmetic of saved reviews. Readers can challenge the judgments by comparing the handwriting.

## How this collection grows

When a real question exposes a weakness, keep the old interpretation, explain what changed and add a test that would catch the mistake next time. New editions go into the [change log](CHANGES.md). The [contribution guide](CONTRIBUTING.md) explains how to submit corrections, examples and new skills. Specific evidence beats a vote.

Please keep living people’s details, personal trees, raw DNA, match lists and restricted scans out of public issues. Share the method and a fictional example instead.
