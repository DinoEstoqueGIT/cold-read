# CEFR Level Check

CEFR (the Common European Framework of Reference for Languages) describes what a reader can understand at six levels, A1 to C2. The framework describes abilities. It does not set sentence lengths or word lists, so the limits below are working limits for this skill, not official CEFR figures. Treat a flagged sentence as a prompt to read it as the reader, not as a verdict.

## What Each Level Can Read

| Level | The reader can follow | Keep out of the draft |
| --- | --- | --- |
| A2 | Short, simple texts on familiar matters with common everyday words. | Idioms, phrasal verbs with a non-literal meaning, passives, conditionals beyond "if X, do Y", any unexplained technical term. |
| B1 | Plain factual texts on familiar topics; the main points of clear standard writing. | Rare idioms, stacked clauses, long noun strings, abstract nouns where a verb works, unexplained technical terms. |
| B2 | Articles on current topics with a clear point of view; detail in their own field. | Dense academic phrasing, culture-bound references, heavy nominalization, jargon outside their field. |
| C1 | Long, complex texts, including outside their own field, with implied meaning. | Little; watch for needless complexity. |

## Working Limits

| Level | Average sentence | Longest sentence | Clauses per sentence | Long words (9+ letters) |
| --- | --- | --- | --- | --- |
| A2 | up to 10 words | 15 words | one, sometimes two | under 8% |
| B1 | up to 14 words | 20 words | up to two | under 12% |
| B2 | up to 18 words | 28 words | up to three | under 18% |
| C1 | up to 24 words | 35 words | no limit | no limit |

`scripts/cefr_check.py` measures the first, second and fourth columns.

## What a Script Cannot See

Read for these by hand at A2 to B2:

- **Idioms and figurative phrases:** "on the fence", "a ballpark figure", "bite the bullet".
- **Phrasal verbs with a non-literal meaning:** "put off", "work out", "come across". Use the one-word verb ("delay", "calculate", "find").
- **Culture-bound references:** sports metaphors, local holidays, brand names used as common nouns.
- **One word, two meanings:** a word used in a less common sense ("address a problem", "table a motion").
- **Pronouns far from their noun:** "it" or "this" pointing back two sentences.
- **Negatives stacked together:** "not uncommon", "cannot be ruled out".
- **Unexplained terms:** any word on the profile's Gloss list with no plain-word explanation beside it.

## How to Bring a Draft Down a Level

- Split a sentence at its conjunction, and start the second sentence with a word that links back to the first.
- Replace an abstract noun with its verb ("make a decision" becomes "decide").
- Turn a passive into an active sentence with a named subject.
- Swap an idiom for its literal meaning.
- Explain a needed term once, in the same sentence, in everyday words.
- Keep the facts. Lowering the level changes the wording, not the content.

## Judging the Result

- **At level:** averages inside the limits, no more than a few flagged sentences, and nothing from the by-hand list at A2 or B1.
- **One band above:** averages past the limits for the profile's level but inside the next level's, or repeated items from the by-hand list. This is an Ease FAIL.
- **A mixed-level audience** (for example B1 with some A2 readers): check against the lower level for steps, prices, warnings and the call to action, and against the higher level for the rest.
