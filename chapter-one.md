# The digit two AIs agreed on

**Genealogy Lab · Chapter 1 · Handwriting exercise · 4 minutes**

[Read the full chapter](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town) · [Try the Buki numbers](corpus/comparison-1893/README.md)

I gave ChatGPT and Claude the same handwritten register. They disagreed about one digit in a four-digit number. The digit worth checking was the one they agreed on.

You can try this with me. You don’t need a family tree, a paid account or any Russian. A pencil will do.

## Take a first look

[Open the register at image 593](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00593.jpg). Find **285** in the margin and look in the first numbered column. Cover the entries above and below. Write down the four digits. Put a question mark wherever you hesitate.

*Source* · Buki, 1875. State Archives of Kyiv Region, 12/3/659, folio 591. If the image is slow, the [Ukrainian Wikisource catalog](<https://uk.wikisource.org/wiki/Архів:ДАКО/12/3/659>) links to the full volume on Wikimedia Commons. Match the folio and margin number because viewers count pages differently. You can also do the next step right here.

## Which digit would you check?

These are the first readings. ChatGPT marked its answer as tentative.

| Reader | 1st | 2nd | 3rd | 4th |
| --- | :---: | :---: | :---: | :---: |
| ChatGPT | 5 | **7** | 4 | 2 |
| Claude | 5 | **1** | 4 | 2 |

Imagine you’re writing a program to catch mistakes. A rule that flags every disagreement would send you straight to the second column. What would it let through?

<details>
<summary><strong>Show the handwriting test and my reading</strong></summary>

I favor **5192**. It was already in my July notes. Both models gave me a 4 in the third position. That’s the digit a disagreement filter would have left alone.

| Compare | Look for |
| --- | --- |
| [Image 592](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00592.jpg) · 5191 | The slant of the 1s. In our number the extra stroke that suggests a 7 appears to belong to the 5. |
| [Image 595](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00595.jpg) · margin 292 | Both 9s in 5199 have tails that reach well below the preceding digit. |
| [Image 596](https://opisi.dako.gov.ua/scans/Fond_F-12/opys_3/F12_3_659/image00596.jpg) · margin 300 | The 4 in 5204 is short and open. Compare its bottom edge with the disputed stroke on 593. |

For a stricter check, ask someone to mix up the examples and hide their labels. Group the marks by shape before you see the numbers. If you can’t distinguish the shapes, leave the digit open.

Now uncover the neighboring numbers. The sequence fits, but a clerk can skip or repeat a number. The tail is why I kept the July reading after the October suggestions. If you can show me an equally long-tailed 4 in this hand, I’d reopen the reading.

I had seen both suggestions by the time I compared the handwriting. That’s why I asked you to write yours down first.

</details>

## How often does that matter?

I could count what a disagreement filter would miss in a **different** register, from 1808. This time I compared a transcription with an index, then went back to a later reading of the same 382 positions.

| First comparison | Positions | Later uncertain | Later different |
| --- | ---: | ---: | ---: |
| Matched | 271 | 6 | 1 |
| Didn’t match exactly | 111 | 25 | 6 |
| Total | 382 | 31 | 7 |

Reviewing the 111 initial mismatches would have caught 31 of the 38 later questions. **Seven questions were hiding in the pile I would have marked done.** Six were uncertain and one differed from the index. We’d still need the handwriting to decide who was right.

[Check the count yourself](corpus/comparison-1808/positions.csv) by filtering `first` to `exact` and counting the rows where `later_revised` is `uncertain` or `different`. The [comparison notes](corpus/comparison-1808/README.md) explain the exclusions and corrections. These figures measure what a review rule would miss in this set. To measure accuracy I’d also need a sample drawn from the whole set, including the rows I never flagged, and independent readings checked against the source.

## Try it on your own page

I start with one page I’m allowed to share. I keep the heading and adjacent rows in view. I use a fresh conversation for each reader and leave out my family tree, the index and any spelling I’m hoping to find.

Copy this prompt into each chat, or hand it to a second reader.

```text
Read the heading and the row I marked.
Copy the writing in its original script before translating.
Give each column its own line. Mark unreadable parts with [?].
For a doubtful mark, give the strongest alternative and point
to a place on this page where the same writer used that shape.
If the page cannot settle it, say what you would need to see.
Keep the literal translation separate from any guesses about people.
```

**If the answer sounds convincing but you can’t find the letters**, ask a narrower question in the same chat.

```text
Which strokes can you see, and which letters did you supply
from context? Give the best competing reading. Tell me where
on the page I can look to decide between them. If the deciding
stroke is missing, keep both readings open.
```

**If the model changes halfway through**, save the first reading and the model label you actually saw. Give the next reader the same crop and first prompt in a fresh chat. Compare the two readings before showing either chat the other answer. If you also change the image, you won’t know whether the better view made the difference.

**If the original is private**, practice here first. You can do the same comparison on paper. Leave living people’s details, DNA matches and anything you don’t have permission to share out of an upload.

Before paying to process a hundred pages, try one more pass on a single row. Pick the **agreement that would change your story most**. It might be a surname, an age, or the word connecting a child to the head of a household. Look for an example that could prove the reading wrong.

I save a note like this alongside the image.

```text
Source and position     DAKO 12/3/659, folio 591, margin 285, column 1
First readings          5742? and 5142
Current reading         5192, favored
Chronology              July notes, then an October check after seeing both answers
Reason                  Tail matches the 9s on image 595
Reopen if               A clear 4 in this hand has the same long tail
What changes            The serial I use to find this entry again
What stays open         Who the person is
```

If you already know the answer, try a second question on [images 594 and 595](corpus/comparison-1875/README.md#compare-two-first-names). Can you use one name to read the other without deciding the two men are the same person?

## From a page to a town

[Read the chapter](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town) or [try the two-page search](town/README.md). A second spelling can lead to a file even when there’s no place name in the title.

## Where to go next

- **One page in front of you** · [Read the whole record](skills/translate-source/SKILL.md) and [compare the clerk’s letter shapes](skills/handwriting-letterform-adjudication/SKILL.md).
- **An index that seems to omit your family** · [Check which records the index actually covers](skills/index-gap-crosswalk/SKILL.md).
- **A correction that changes your tree** · [Try a two-minute exercise about a child described as a ward](exercise/README.md). Decide which claims survive before opening the answer.

If you find a better comparison, [send the archive reference, the exact position and the mark that changed your mind](CONTRIBUTING.md). Keep private family information and restricted images out of public replies.
