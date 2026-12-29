# What to try after your first AI translation

A page of family history can answer a question you didn't know to ask. When I found a visitor in someone else’s household, I finally had a place to look for a more precise birthplace. I also had to decide how much I could still say if the visitor turned out to be somebody else.

Here are three ways to try that kind of research. Each starts with an approach you can read about elsewhere. Then there’s a test you can run on the records in this repository. The links below cover December 22–29, 2026. Dates for repositories identify the versions I read. The articles have publication or update dates. I compared the methods described in the links. I did not run the other projects against the same records or score the tools.

## I have a name but can't find a record

[Using a Mac for family history](https://9to5mac.com/2026/12/28/ai-for-family-research-mac/) (Dec 28) starts with a name and a place. [Ashkenazi Genealogy](https://github.com/Mathias5/ashkenazi-genealogy/blob/c0d033217343f58cad63dd46d57894aecaf0b626/README.md) (Dec 26) gives an invented example of one man with five names across different languages. [The Ukrainian research guide](https://github.com/pavlo-kulyk/ukrainian-genealogy-skill/blob/17840de10c6ce1a5efa6b779b29f784272d011e1/README.md#english) (Dec 28) recommends using indexed neighbors to find the right book and then reading the year.

**Try the reverse.** Leave the place out of your search. In [the opening example](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town), the archive title omits both Buki and Uman. The family name breaks across two lines on the page. Save the pieces and the joined word. Search each spelling without the place. If you find the family elsewhere, the next question is *why was this record created there?*

[Try it in a minute with invented names](town/README.md#try-it-here). For an actual search, look under V in the [Buki synagogue file](corpus/buki-synagogue/surnames.md#v) and [the relief list](corpus/relief-1893/surnames.md#v). Which entry supplies a father’s name? Save four locations before you attempt a single match.

## I want to index a town

[Genealogy Guide RU](https://github.com/shefelchana/genealogy-guide-ru/blob/6b11da83af1251f59547d69a3d59019bb8d8e57a/en/guide/0-start/05-plan-timeline-place.md) (Dec 25) builds a research file around the town. [Lithuanian Genealogy Archives](https://github.com/vytautasvers/lithuanian-genealogy-archives/blob/5a38cf8c0058fc454d8b0091250bc864bbda0350/README.md) (Dec 26) makes digitized collections searchable by volume. [Agentic Genealogy](https://github.com/kravtsovd/agentic-genealogy/blob/a2a1d006fc7bdd021f5628303d24ea0aa382d0ef/README.md) (Dec 28) records how much of each source was actually checked.

**Try a count that can fail.** If you plan to keep one record per line number, predict how many entries a list ending at 389 will give you. Now look for the neighbors of row 120 in [Talne](corpus/relief-1893/talne.tsv). Next count the entries in list B with row number 71 in [Ladyzhinka](corpus/relief-1893/ladyzhinka.tsv). One list skips nine numbers. The other repeats a number. A search result can be missing because of a database key you chose yourself.

For a Russian Empire census, keep the visitor as well as the household head. Give birthplace, registration, usual residence and actual presence separate columns. For a school register or a ship manifest, copy that form’s headings first. An address can be a destination, a residence or the home of the person paying the fare.

## Two readers agree. Is the question settled?

[The Ottoman Genealogy Pipeline](https://github.com/srrbyrmm-arch/ottoman-genealogy-pipeline/blob/a09da1c507e582e9b4280745ddce7a716b0d033e/README.md) (Dec 22) describes a second reading and attention to the margins. [Research in the former USSR](https://github.com/sourcedoradus/ex-ussr-genealogy-research-skill/blob/0d55b14e1398f3fdbaca05f181d7908216651e1d/README.md) (Dec 29) separates case records from the chain of evidence. [Our Family Tree](https://unserstammbaum.app/en/blog/family-tree-with-ai-claude-chatgpt) (updated Dec 28) follows contradictions through a sourced tree. [A Christmas Eve genealogy essay](https://hils.substack.com/p/emergency-christmas-eve-genealogy) (Dec 24) is a reminder to ask how a family account came to be written.

**Try removing one inference.** If the two Leahs in [the census example](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town#two-leahs) are different women, the visitor still gives a town. The wife still gives a district. Drop the link between them and show exactly which sentence you would change. Then try [a case where the name and date can both be right](corpus/buki-synagogue/README.md#was-he-alive-in-1903), yet a family history based on them could be wrong.

**If you have a spreadsheet**, filter the [1808 table](corpus/comparison-1808/positions.csv) to the 271 matches in the first pass. Pick 25 rows at random before looking at the last reading. Did you catch any of the seven fields a later reader questioned? [Calculate the odds](skills/sample-agreements/SKILL.md). Matching a prior index measures agreement. Verifying a reading takes you back to the page.

[The process in one picture](process.svg) · [Browse the towns](corpus/places.md) · [All the instructions](skills/README.md)
