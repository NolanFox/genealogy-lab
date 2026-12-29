---
name: resolve-place-namesakes
description: "Separate places with the same spelling in imperial census work, then check the district and volume sequence before linking a household."
---

# Which Antonivka?

Use this whenever a familiar place turns up in a new book or a family seems to have moved. The input is a page, its heading and the inventory for the right year. The output is a list of plausible places and the evidence that would separate them.

## Try it with an actual inventory

In [the 1897 file list](../../corpus/places.md#antonivka), filter on Antonivka. You should see three groups. One has a fourth part, another has only one listed file, and the last has a fourth part too. Even **Antonivka, part 4** is insufficient.

| Copy this from the heading | What it settles |
| --- | --- |
| Posukhivska, village, census district 8 | Check 384/12/178–181. The fourth part is 181. |
| Shaulyska, village, district 15 | Check 384/12/372. A fourth part would require more evidence. |
| Rusalivska, town, district 19 | Check 384/12/462–465. The fourth part is 465. |

## Repeat it

1. Copy the original spelling, settlement type, administrative area and both district numbers independently. A volost was a local administrative subdivision. If a field is absent, write “unknown”.
2. Search for the place alone. Then search adjacent inventory numbers, the district, and a second spelling. A late addition can be far from the rest. In Talne, check file 523 alongside 281–302.
3. Give each candidate its own row with archive, series, file, sheet, date, source spelling, modern search forms and a conflicting clue. Look at the cover and first heading. Record any disagreement.
4. Compare the place's role on each page. Registration, current location, permanent home, birthplace and the office that issued a document can all differ.
5. Delay assigning map coordinates if two candidates survive. State which image or field would decide between them. Keep unresolved cases searchable.

**Try to break it.** Hide the district on file 465. A lookup by place and part must again return 181 as a rival. Change the spelling of the search key and confirm that the original wording survives.

[Start a town corpus](../locality-corpus-bootstrap/SKILL.md) · [Read the form](../read-census-column/SKILL.md)
