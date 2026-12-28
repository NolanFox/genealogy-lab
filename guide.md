# Three ways to read a record from Uman

A household, a registration and a birth answer different questions. Start with the reason a clerk made each list. Then decide what it can tell you.

| Year | Volume | Catalog reference | Source |
| --- | --- | --- | --- |
| 1808 | Uman district roster with a Buki section | [ДАКО 1/336/879](<https://uk.wikisource.org/wiki/Архів:ДАКО/1/336/879>) | [68 PDF pages](<https://commons.wikimedia.org/wiki/File:1808_год_перепись_евреев_Уманского_уезда.pdf>) |
| 1858 | Uman town and district revision lists | [ДАКО 280/2/1496](<https://uk.wikisource.org/wiki/Архів:ДАКО/280/2/1496>) | [799 PDF pages](<https://commons.wikimedia.org/wiki/File:1858_год._Ревизские_сказки_купцов,_мещан_христиан_и_евреев_города_Умани_и_Уманского_уезда.pdf>) |
| 1888 | Uman birth register | [ДАЧкО 931/1/2469](<https://uk.wikisource.org/wiki/Архів:ДАЧкО/931/1/2469>) | [102 PDF pages](<https://commons.wikimedia.org/wiki/File:ДАЧкО_931-1-2469_Метричні_книги,_Умань._Народження_(1888).pdf>) |

The references lead to Ukrainian Wikisource. The source links open Wikimedia Commons file pages with a page selector. These are community-hosted copies. The page counts describe the digital files checked on 28 December 2026. The [tab-separated catalog](volumes.tsv) carries these citations plus four census volumes.

## 1808 · Try this in Buki

Open the first source at page 1. Compare the stamp at lower left with the catalog link. The stamp appears to read **1/336/874**, while the catalog entry is **1/336/879**. Keep both numbers in your citation until the archive confirms the reference. They point you to a single digital volume here.

Turn to PDF page 42 and look for the Buki heading on the right, at manuscript folio 39. A page number and a folio number can differ because one image may show two facing leaves. The cover describes a trade-related list. Check who qualified for the list before drawing conclusions about anybody missing from it.

## 1858 · Follow the columns

The revision lists cover merchants and townspeople in the city and district. Find a town heading and read the column headings across the spread. Keep the previous revision and the current revision in separate fields. A household's registration alone cannot establish where each member lived.

## 1888 · Count events

A birth register records events. On one entry, identify which date belongs to the birth and which dates describe later steps. If the heading is unclear, leave the date's meaning open. Counting everyone mentioned in an entry would inflate a birth count.

## Try a correction without family data

[Run the fictional exercise](exercise/README.md) to test which claims change when a relationship word is corrected. The example is independent of all three historical volumes. It uses Python’s standard library and works offline.

## Corrections and withdrawals

For each update, check the catalog and file together, record the review date, then rebuild this guide and its table in an empty directory from reviewed entries alone. Compare both files against the previous edition and test each link. Include a short change note for a revised reference.

If a citation raises a concern, remove its row and associated notes from both files, rebuild, and check the new edition before replacing the old one. Record only the date and a brief reason for withdrawal. Earlier copies can persist.
