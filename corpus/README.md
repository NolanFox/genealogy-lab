# Working with the corpus

**[Try the Buki puzzle without installing anything](comparison-1893/README.md)** · [Machine-readable guide to 17 tables](manifest.json) · [For an AI reader](../llms.txt)

The guide gives the unit, row count, fields and file digest for each table. Resolve paths relative to this folder. Count only the four tables labeled `position` when rebuilding the name search. Use `python3 -B manifest.py` here to check the files.

**[Search both collections in one file](search.html)** · Choose **Download raw file** on GitHub and open the saved HTML in a browser. Search for `Аврум Вишнев` or `Avrum Vishnev`. Choose **Compare** on the relief entry and one synagogue entry. Click the PDF numbers to look at the handwriting. Which page supplies a father’s name? You can change the search while keeping the first entry.

The 1,926 entries include repeated names. The file contains no scans and sends no searches. To browse on GitHub use [relief surnames](relief-1893/surnames.md) or [synagogue surnames](buki-synagogue/surnames.md). To reproduce the offline search, run `python3 -B build_search.py` in this folder and `node test-search.cjs` for comparison and navigation tests.

**[Buki synagogue and prayer houses](buki-synagogue/README.md)** · Search 1,097 entries, including 84 with Hebrew letters.

**[Find a name in the 1893 relief lists](relief-1893/README.md)** · Buki, Ladyzhinka and Talne

**[Find your town](places.md)** · [Read a census](#the-two-returns) · [Review the original handwriting](fields.tsv) · [Compare ten migration cases](../translation/README.md)

## Same word, different answer

| Look at the heading | Russian | How I read it | Where to check |
| --- | --- | --- | --- |
| 1893 · Petition for relief | за неимѣніемъ **хлѣба** | For lack of **bread** | [Justingrad, F06](places.md#justingrad) |
| 1897 · Occupation | Скупщикъ **хлѣба** | Buyer of **grain** | [Zelenyi Rog, F11](places.md#zelenyi-rog) |

If a translation tool always substitutes the same English word, save the conflicting examples together. Let the heading, neighboring words and purpose of the form decide which translation fits each time.

Start with a place and a record type. Search [catalog.tsv](catalog.tsv) for a town name or an archive reference. Use [volumes.tsv](../volumes.tsv) for verified links to community-hosted copies. Compare the printed cover and the manuscript heading before deciding whether a source includes the person or community you want.

## What each table represents

| File | Unit | How to interpret it |
| --- | --- | --- |
| [Buki synagogue and prayer houses](buki-synagogue/README.md) | 1,097 name entries | Includes 84 readings in Hebrew letters, 68 of them fragments. A signer may be acting for another person. |
| [Relief lists](relief-1893/README.md) | 829 written positions | Three town tables and an offline Cyrillic and Latin search. These cover named heads, with selected alternatives. |
| [43 fields](fields.tsv) | Original-script excerpts grouped by place | Short readings from published work on seven localities, including disputed letters. Each row points to the illustrated account and carries a locator. |
| [36 observations](../translation/records.tsv) | Statements grouped into ten cases | A place in a petition can differ from where someone lived. Try withdrawing one piece of evidence. |
| [1897 Uman guide](uman-1897.tsv) | 149 selected inventory files | Census districts, counting areas and links. Includes administrative files and summaries. See [scope](#how-to-use-the-1897-guide). |
| [Catalog](catalog.tsv) | 314 entries from a regional source register | Includes overlapping sources and index derivatives. One entry can refer to several files or to part of one file. Tags are search aids. |
| [Finding list](../finding-list.tsv) | 173 distinct references | Standalone archive coordinates extracted from research notes. Other coordinates are compound, unresolved or described differently. |
| [Volumes](../volumes.tsv) | Seven digital volumes | Catalog and scan links with dates of review. Page counts refer to file pagination. |
| [Field readings](readings.tsv) | Nine selected fragments | Original script, simple Latin reading, English meaning and a comparison. Some parts of a single cell are separate rows. |
| [Household totals](../census.tsv) | Two returns | Selected counts and a status letter. These are exercises in interpreting the written form. |
| [1893 comparison](comparison-1893/README.md) | 260 earlier names, 260 paired counts and 13 controls | Join to existing Buki rows by ID. There are 11 readable subtotals, one clipped subtotal and a grand total. |
| [1808 comparison](comparison-1808/README.md) | 382 paired positions | Five stages of agreement with a saved index. The table omits the underlying values. |
| [1875 comparison](comparison-1875/README.md) | 184 fields on four images | First-pass comparison and later verdicts. Only 65 fields were adjudicated. Try the linked handwriting exercises. |

The catalog’s row numbers belong to this snapshot. Cite the archive, fond, inventory, file, page and row where possible. Year mentions include endpoints of ranges, later references and dates of copies. Place terms come from a fixed vocabulary and can include an administrative district or a comparison town. Record tags come from keywords. A missing tag is inconclusive. The 71 unresolved reference fields require further catalog work. Rows with no independent source coordinates can still have an index lead.

## How to use the 1897 guide

Find the place in [the list](places.md). The file number after **384/12/** identifies the archival file. The next two numbers describe its census district and the area counted within that district. A part number divides one unit into several files. Keep these numbers separate when you write a citation.

- **Same spelling, different place.** Even “Antonivka, part 4” leaves two candidates. District 8 points to file 181. District 19 points to 465. [Try the exercise](../skills/resolve-place-namesakes/SKILL.md).
- **A missing tag.** Podibna has no place tag in the regional catalog. The series inventory leads to files 389–393. The visitor is in 393.
- **A gap in the numbering.** Check [Talne](places.md#talne) in file 523 for the sugar factory. A search that stopped at 302 would miss it.
- **A misleading tag.** R0096 mentions Buki. The [heading for 443](<https://uk.wikisource.org/wiki/Архів:ДАКО/384/12/443>) places the file at Kriachkivka in Ivankivska volost. Keep the original tag as a search lead.

### Sources and limits

I selected files for the city, suburbs and places I wanted to compare from the [Ukrainian Wikisource inventory, DAKO 384/12](<https://uk.wikisource.org/w/index.php?title=Архів:ДАКО/384/12&oldid=1003930>), credited there to Boris Finkelstein and the Wikisource contributors. Checked December 29, 2026. These are my own search labels and summaries. District, counting area and part follow the inventory. A blank means the number was unclear or absent in that listing. I kept the inventory's gap in numbering and flagged file 282 for its inconsistent volost. The tags may include a nearby estate or an administrative area.

The table records a separate item heading for 145 files. For 302, 464, 465 and 466 the link returns to the inventory. The separate page for 302 lacked a usable heading, and I couldn't check the other three directly. The revision column identifies the Wikisource version reviewed. This is a partial guide to finding files. It does not establish who appears there or that a particular scan is available.

In [fields.tsv](fields.tsv) the locality identifies the source setting, which may differ from a person’s home. The 43 rows repackage my earlier readings, including several fragments from the same page. They overlap the older readings and the migration cases. **Never add those totals to count people.** A slash surrounded by spaces usually marks a line break. Brackets preserve alternatives, editorial marks or doubts. Ellipses mark omitted text. The Latin spelling helps find variants and is not a formal transliteration standard. DAKO refers to Kyiv Oblast, DAChO to Cherkasy Oblast, TsDIAK to the central historical archive in Kyiv and NHAB to the national historical archive in Belarus.

## Recheck the counts

Run `python3 -B check.py` from the repository root. If you update the tables, regenerate [the place index](places.md) with `python3 -B corpus/places.py --write`. Inspect every new place and source before sharing a copy. Keep personal and restricted data in a separate private directory.

Use [positions.csv](comparison-1808/positions.csv) to compare the initial and revised readings. Filter [verdicts.csv](comparison-1875/verdicts.csv) by initial comparison before interpreting any reader totals. Each folder includes a standalone checker. These files count positions and fields, respectively. Neither total measures people or newly identified relatives.

## The two returns

Use [Podibna](<https://uk.wikisource.org/wiki/Архів:ДАКО/384/12/393>) and [Zelenyi Rog](<https://uk.wikisource.org/wiki/Архів:ДАКО/384/12/503>). The image numbers in the readings follow the JewishGen sequence. A different viewer can start with extra title pages. Match the form and the household as well as the number.

1. On the Podibna return, Form Б, sheet 8, compare the marital-status marks for the wife in row 2 and guest in row 4. Look for an open upper stroke. Preserve the guest’s relationship to the head separately from her status.
2. Read columns 8, 9 and 10 separately. The registration, ordinary residence and temporary visit are three different facts. On the second return find Form А and the two-person household with a husband aged 61 and wife aged 60.
3. On each cover read the first two pairs of totals. Within each pair the first count is men and the second women. Compare people present to permanent residents.

<details><summary>Compare your result</summary>

Podibna shows 1 man and 3 women present, versus 1 man and 2 women resident. The guest accounts for the extra woman. Zelenyi Rog shows 1 man and 1 woman in both counts. The difference alone cannot identify a person, establish where she slept or prove a duplicate in a final population table.

</details>

## From an image to a translation

Keep the image and row references, original language, normalized search spelling, literal English, alternatives and interpretation separate. Use the [early volumes guide](../guide.md) to see why a place on a revision list and the place where someone lived may differ. The 1808 roster has an unresolved cover and catalog discrepancy. The field table uses the online reference.

This edition shares descriptions and selected readings. It does not redistribute provider indexes or host scans. A link identifies a custodian or copy. Consult the host before redistributing material.
