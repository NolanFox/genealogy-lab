# When two readers agree, what can still go wrong?

Take a page from your town. Before you tell either reader the surname you want, ask how many entries are on it. You can try every example below in a browser.

![Count the rows, collect two readings, compare them by position, store identity links separately, and search the next source.](process.svg)

## 1. A row that disappears

[Open the Ladyzhinka table](corpus/relief-1893/ladyzhinka.tsv) and find **656-148**. What happens if you save one answer per file, page, list and row number?

<details>
<summary>See both sides of page 22</summary>

| File | PDF | Side | List | Row | Proposed reading |
| --- | ---: | --- | --- | ---: | --- |
| 1/129/656 | 22 | Left | B | 71 | Хаимъ Александрійскій |
| 1/129/656 | 22 | Right | B | 71 | Янкель Остеръ |

Leave out the side and one household can overwrite the other. Both readers might agree on every letter. In [Talne](corpus/relief-1893/talne.tsv) the opposite happens. The clerk goes straight from 120 to 130 on PDF page 14. The last number is 389, but you can point to only 380 entries. [Find the original volumes](corpus/relief-1893/README.md).

Count the marks on the page before numbering your spreadsheet. When numbers repeat even on one side, add a sequence for the physical order. Keep the clerk’s number in another column.

</details>

## 2. A word you can read perfectly

What would you write for **хлѣба**? Here are two places to try it.

| Field | What the clerk wrote | Context |
| --- | --- | --- |
| [F06](corpus/fields.tsv) | за неимѣніемъ хлѣба | A Sabbath petition, Justingrad |
| [F11](corpus/fields.tsv) | Скупщикъ хлѣба | A census occupation, Zelenyi Rog |

<details>
<summary>Show the two translations</summary>

The petition describes a lack of **bread**. The occupation is a buyer of **grain**. A glossary keyed only to the word would quietly get one of these wrong. Save the phrase, the heading, and your reason for translating it that way. Try the same exercise with a term for an occupation or a family relationship in your language.

</details>

## 3. A fact you can take back

Compare [the two census crops](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town#two-leahs). Cover the names. What does each birthplace cell actually say?

| Position | Direct evidence | If the women are different |
| --- | --- | --- |
| F13 · Zelenyi Rog, image 64, row 2 | Kovel district | The wife’s town remains unknown. |
| F18 · Podibna, image 86, row 4 | Town of Kovel | The visitor still gives a town. |

If the rows belong to one woman, you have a possible birthplace for the wife at town level. Remove that one link. If your spreadsheet still shows a town for the wife, find where a guess got copied into a source column. [Try the withdrawal exercise](town/README.md#try-it-here).

## 4. A spot check that passes

Open [the 1808 comparison](corpus/comparison-1808/positions.csv). Filter `first` to `exact`. Of those 271 matches, a later reading puts six in doubt and one differs. If you had drawn 25 of those rows at random, how often would all 25 still look fine?

<details>
<summary>Calculate it without simulating a single draw</summary>

There are 264 rows still marked exact. Divide the number of ways to pick 25 of those by the number of ways to pick 25 of all 271. A spreadsheet can do it with `=COMBIN(264,25)/COMBIN(271,25)`.

| Random matches checked once each | Chance of missing all seven |
| ---: | ---: |
| 25 | 50.38% |
| 50 | 23.56% |
| 100 | 3.80% |

These numbers describe this set after the later reading. A question can be a new mistake. You cannot use this table to estimate an AI tool’s accuracy on the next book. [Recount the categories](corpus/comparison-1808/README.md).

</details>

[Choose a sample for your own book](skills/sample-agreements/SKILL.md) or [try the three-line ledger puzzle](skills/audit-numeric-register/SKILL.md). The ledger has more than one solution even when you know every column total.

**One more test for a town index.** A clerk puts a second name under the first. A prior index says the second person inherited the house. [Cover the surnames and try three property entries](skills/correction-pattern-transfer/SKILL.md#did-the-second-owner-inherit-the-house). The examples are invented so you can practice before you open the next book.

## Which Srul Kagan?

Try this on two lists from Buki. In the [1893 relief list](corpus/relief-1893/surnames.md#k) find Срулъ under Kagan. In the [synagogue file](corpus/buki-synagogue/surnames.md#k) find Срулъ-Гершъ under the same surname. Should one search return both? Should one family tree entry collect both?

<details>
<summary>Read one more word before you decide</summary>

| Open the scan | Find the row | Read the father’s name |
| --- | --- | --- |
| [Relief list](corpus/relief-1893/README.md) | PDF 11, right, 173 · Срулъ **Янкелевичъ** Каганъ | Yankel. Compare the same middle word on the line above. |
| [Synagogue records](corpus/buki-synagogue/README.md) | PDF 14, right column · Срулъ-Гершъ **Ха‐** / **имовъ** Каганъ | Chaim. The clerk ran out of room. Rejoin the two parts for searching. |
| [Same file](corpus/buki-synagogue/README.md) | PDF 200 · Срулъ-Гершъ **Хаимовичъ** Каганъ | Chaim again, with a longer ending. |

I want a search for Srul Kagan to find all three. I’d keep the relief entry separate. A shorter given name is easy to explain. The two different fathers take more work. Even if I’m sure of the letters, a clerk could have recorded the wrong father. I’d look for an independent record naming the father and another member of the household.

**Turn the page.** On image 200 the man was elected. On 201 the authorities confirm the appointments for three years and order the men to take an oath. I can now record the confirmation. I still don’t know from these pages whether he took the oath.

</details>

## Set up the next book

1. Make a page list with the image link, printed page, side, first and last entries, and physical count. Record blank, duplicate, missing and inaccessible pages.
2. Give each reader a fresh copy of the [field table](translation/blank.tsv), image and headings. Leave out your tree. Record any earlier index or answer the reader has seen.
3. [Compare the two passes](skills/matched-pass-replay/SKILL.md). Keep unmatched rows from both sides. Reopen the scan for disputed cells and key claims. Save earlier readings and corrections together.
4. [Keep proposed links separate](skills/withdraw-record-link/SKILL.md). In a Russian Empire census, check birthplace, registration, usual residence and where the person was counted independently. Compare a patronymic with another source before relying on it.
5. Try a spelling from the page in a broader catalog. Record the query and date even when it finds nothing. Check neighboring spellings and [other towns with the same name](skills/resolve-place-namesakes/SKILL.md). Add the next page to the list.

[Seven projects and three articles to try with these records](reading-list.md)

[Browse the public corpus](corpus/places.md) · [Read the story](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town) · [Open the diagram on its own](process.svg)
