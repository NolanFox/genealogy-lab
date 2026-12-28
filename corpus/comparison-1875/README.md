# Could both readers be wrong?

Try three questions in the 1875 Buki register. The State Archives of Kyiv Region (DAKO) holds the volume under **12/3/659**. The links point to the archive’s numbered images. If a direct link fails, use the reference and image number in the archive viewer. These notes report an earlier review. They preserve examples where a reader changed the interpretation or left the writing open.

## Read the digits before checking the sequence

On [image 593](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00593.jpg), folio 591, find **285** in the margin. Cover the neighboring numbers. What is the four-digit serial in column 1?

<details><summary>Compare the three controls</summary>

ChatGPT tentatively read **5742**. Claude read **5142**. The review favored **5192**. Compare the slant of the second digit with the 1s in **5191** on [image 592](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00592.jpg). The apparent extra stroke belongs to the 5. For the third digit, compare the long tails of both 9s in **5199** beside margin 292 on [image 595](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00595.jpg) with the open, short 4 in **5204** beside margin 300 on [image 596](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00596.jpg).

Continuity supports 5192, but a clerk can repeat a number. The reviewer had already seen suggested readings. See field 9 in the table. Four adjacent serials account for four of the six verdicts favoring neither reader. They share a handwriting problem.

</details>

## Compare two first names

Find the first name beside **291** on [image 594](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00594.jpg). Then look beside **292** on [image 595](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00595.jpg). Trace the opening strokes and the lower extension of the second letter.

<details><summary>Check the readings</summary>

For 291 the alternatives were **Шуко?** (Shuko?) and **Ицко** (Itsko). The latter matches the opening of **Ицко Аврумовичъ** (Itsko Avrumovich) at 292, where both readers recorded the same first name. The comparison supports the letters. It gives no reason to merge the two people. Field 90 has a verdict. The control at field 112 has no verdict.

</details>

## Read the issuing office separately

Stay with **291** on [image 594](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00594.jpg). In column 10 read the province first, then the town and document number. Which parts can you defend independently?

<details><summary>Check the readings</summary>

The rivals were **Тетиевской … Кіевск.** (Tetiev, Kyiv province) and **Тельшевской … Ковен.** (Telshe, Kovno province). The province abbreviation **Ковен.** led the reviewer to favor the second reading for the city council. For another example compare **299** on [image 596](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00596.jpg), where the province is clearer than the town. An issuer alone cannot establish residence or birthplace.

The document number at 291 went the other way. The reviewer favored **3246** over **3266**, with moderate confidence. Claude also offered 3246 as an alternative. Fields 93 and 94 show why the primary reading and its alternatives matter.

</details>

## Recount the verdicts

Run `python3 -B check.py` here with Python 3.9 or later, or filter [verdicts.csv](verdicts.csv). Each row represents one field, including headings and marks. The number identifies a row in this edition. The field type describes the column or content, without reproducing the register or an index.

| Initial comparison | Claude only | ChatGPT only | Both | Neither | Unresolved | Outside review |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Agreement | 0 | 0 | 1 | 0 | 1 | 118 |
| Minor difference | 6 | 2 | 0 | 0 | 3 | 1 |
| Conflict | 36 | 6 | 0 | 6 | 2 | 0 |
| Only Claude supplied a reading | 2 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **44** | **8** | **1** | **6** | **6** | **119** |

The initial comparison and the later verdict answer different questions. Agreement describes what the readers wrote. A verdict records which reading the reviewer favored. Only 65 of 184 fields received a verdict. A blank verdict became `outside`, even when both readings agreed. The other six open cases received explicit `unresolved` verdicts.

The reviewer saw the alternatives. The 65 fields include every conflict and just two agreements. Two Claude-only verdicts lack a competing reading. For 50 direct conflicts, 36 favored Claude, six ChatGPT, six neither and two remained open. These counts cannot rank models in general. The offline check reproduces the arithmetic. A fresh reading requires the pages.
