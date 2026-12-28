# One word, three claims to reopen

A guide to correcting a family register without losing what you knew before. Every person, place and document in this exercise is invented.

## Try it first

An old household roll lists a child. The index says **daughter**. A separate school tally identifies the same child in the same year and gives the same age, twelve. The name could be Nivvu or Nivvo. You widen the crop, locate the relationship column and read **ward** in the child's row.

Which of these statements would you keep?

1. The child was twelve.
2. The register identifies Vezzu as a parent.
3. Vezzu lived here with a twelve-year-old daughter.
4. The child's name was definitely Nivvo.

<details>
<summary>Compare your choices with the evidence</summary>

Keep the age. Reopen the parent link and the sentence that relies on it. Leave the name unresolved. The new reading does not establish that the two people were unrelated. The old index and the roll share one source.

</details>

## Run the check

With Python 3.8 or later, run `python3 -B replay.py`. The example uses the standard library, runs offline, and needs no account, keys or personal files. Run just the tests with `python3 -B -m unittest -v replay`.

The script stores a first reading and a revised copy, flags the affected chain of claims, and checks that the independent age statement survives. It rejects a pair of copies as independent evidence. A second fictional test corrects “born in Reed Market” to “registered in Reed Market.” It reopens the birthplace claim and notes derived from that reading while preserving a residence claim based on a separate rent roll. It has no image reader, language model or tree editor.

## Apply the method

Read the [register review instructions](../skills/review-register-corrections/SKILL.md). For an independent test, have two people read the same page without sharing answers. Reveal the index only after they save their observations. Track where a later reading disagrees with an apparent match. Keep uncertain fields open and the original text intact.

When reporting problems, use invented examples. Leave out real people, private documents, login links, transcripts and family files.
