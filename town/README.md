# Try two pages from your town

Can a second spelling find a file the first one missed? The people, places and catalog titles in this exercise are invented.

## Try it here

Two households are recorded in the same year. You know a name as Нивву. A visitor gives it as Нивво. Search these titles once for each spelling. Which file is easy to miss if you add the town to your query?

| File | Catalog title | In English |
| --- | --- | --- |
| F17 | Прошение Нивво | Nivvo’s petition |
| F34 | Нивву и Нивво в списке жителей | Nivvu and Nivvo in the residents’ list |
| F56 | Книга регистраций | Register |

<details>
<summary>Check my search</summary>

Нивву finds F34. Нивво finds F17 and F34. F17 names no town. Searching with a town requirement would miss it. I have two distinct files to open and no proof that the two spellings describe the same person.

</details>

The woman on the roll is 60. The visitor is 62. Both say they live in Cloud Orchard and are registered in Silver Leaf. The roll gives a birth district, Amber. The guest book gives the same district and a town, Copper Gate. If the link between the two women turns out to be wrong, what do you lose?

<details>
<summary>Undo the link</summary>

The woman on the roll still comes from Amber district. I’d remove Copper Gate from my notes about her. The visitor still gave Copper Gate as her birthplace. Neither translation changed.

</details>

## Run it offline

**Without Python** · Open [try.html](try.html) on GitHub and choose **Download raw file**. Open the saved file in a browser. You can change spellings and try the link in either direction.

**With Python** · Download the [repository ZIP](https://github.com/NolanFox/genealogy-lab/archive/refs/heads/main.zip) and extract it. Run these commands from the `town` folder containing [town.py](town.py). You need Python 3.8 or newer and no extra packages.

```sh
python3 -B town.py
python3 -B town.py --pair Roll:1:4 Guests:2:7
```

The first command compares two readings of 14 cells. The readers agree on 12. One says weaver where the other says laundress. One missed a note entirely. With your own pages, check the image for those two cells and for the agreement the script picks at random.

Now look at the names. **Нивву** finds F34. **Нивво** also finds F17, a petition with no town in its title. Beside each spelling you can see the exact cell and reader it came from. F34 counts once even though both spellings appear there.

The second command puts two rows side by side. Their home and registration match. The ages differ. Could this be the same person? Look for a parent, spouse or date that would contradict your guess.

Only the visitor’s form gives **Copper Gate** as her birth town. Take away the proposed link and all you have for the woman on the roll is **Amber district**. Run the first command again. Nothing was merged or saved.

## Use your own records

1. Pick two pages. Keep the images and a list of their archive references in a private folder outside this repository. Use a short, unique book ID for each source. Count the rows and columns directly on the images so you can spot a gap both readers missed.
2. Give each reader the same page, with headings visible, and keep their answers separate. For a model, start a fresh conversation for each reading. Only share images you have permission to share.

   > Copy the headings, then copy every row in the original language. Keep page, row and column numbers. Mark any doubtful letters with [?]. Then translate each cell into English. Keep residence, registration, birthplace and the place of a visit separate.

3. In your private folder, make a UTF-8 tab-separated file called `readings.tsv`. Copy the header from [the example](readings.tsv). Use a spreadsheet with columns set to text. Add one line per cell per reader. Order doesn't matter.

| Columns in order | What to put there |
| --- | --- |
| `book`, `page`, `row`, `column` | The physical position on the image. Number the rows yourself if necessary. Use identical labels for both readings and leave colons out of these four fields. |
| `field` | A short label based on the heading. Use `name` or `surname` for search terms. Keep `birth_district` and `birth_town` distinct. Use each label once per row per reader. |
| `reader` | `A` or `B`. Omit the line if a reader missed the cell. |
| `literal`, `english` | Original spelling and translation. A blank, question mark or square bracket in either column sends the cell to review. |

4. Optionally add [titles.tsv](titles.tsv) with columns `item` and `title`. Give each saved catalog title a unique archive ID. Without this file the script lists spellings to try yourself.
5. Replace the folder path and both sample row IDs below with yours. Each ID is `book:page:row`. Change the seed to sample an agreement again.

```sh
python3 -B town.py --data "/path/to/your/folder" --seed 7
python3 -B town.py --data "/path/to/your/folder" --pair Roll:1:4 Guests:2:7
```

## How to judge a result

The script reads local text files and prints to your terminal. It never sends data, calls a model, fetches a catalog or writes a family tree. It compares both the literal and English exactly after trimming outer whitespace. Both readers can make the same mistake. “Only” means the two readers agreed on a value in just one row. When the other row has an unsettled reading, the summary marks it for review. A dash in the comparison means no cell was supplied. `review` means the readings need checking.

Every unmarked original name spelling is a search lead, even when the readers disagree. The search ignores case and uses Unicode NFC normalization. It checks for a substring, so a short name can match a longer one. A different ending or a line break can hide a real hit. Check the full file before drawing conclusions from a title.

Run the tests with `python3 -B -m unittest -v test_town`.

## The historical example

In [the chapter](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town), the difference between **Борух** and **Берух** mattered. The [Kyiv archive catalog](https://archium.dako.gov.ua/files/279957/) names a father and son. What would you need to tie them to a particular household?

I’m grateful to **Maxim Spivakovsky** for putting [the inventory on Wikimedia Commons](<https://commons.wikimedia.org/wiki/File:ДАКО_фонд_12_опис_29.pdf>). See [page 26, first row](<https://commons.wikimedia.org/w/index.php?page=26&title=File:ДАКО_фонд_12_опис_29.pdf>). I found the catalog entry before the scan was available there. I still haven’t read the ten leaves it describes. You can also use [Spivakovsky’s Cherkasy index](https://archival.name/ukraine/cherkasy-civil-registers-1919-1938/) on Archival.name and [JewishGen’s Ukraine database](https://www.jewishgen.org/databases/Ukraine/) to find records in other collections.

For your own search, use [the translation instructions](../skills/translate-source/SKILL.md), [the town file](../skills/locality-corpus-bootstrap/SKILL.md) and [the archive search](../skills/archive-catalog-mining/SKILL.md). At each step keep the archive reference with the spelling. Check restrictions before sharing any image or transcript.
