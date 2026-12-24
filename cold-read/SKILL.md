---
name: cold-read
description: Read a finished draft as its target reader, grade it pass/fail on actionability, ease, reader fit, uniqueness and flow, then rewrite only the passages that failed. Use when the user asks for a cold read, a reader test, a reader review, "will my audience get this", "read this as the customer", or types /cold-read on a blog post, web page, email, social post, or other copy written for a specific audience.
---

# Cold Read

## Purpose

Style guides and linters check copy from the writer's seat. Cold Read checks it from the reader's seat: can the person the piece is for read it once, trust it, and act on it?

The skill grades the draft on five pass/fail tests, then rewrites only what failed. Every other word stays as the writer wrote it.

## Inputs

1. **The draft:** an attached file, pasted text, or the draft from this conversation.
2. **The reader:** a profile from `profiles/`, a profile the user supplies, or a description of the audience.
3. **The brief (optional):** title, keywords, word count range, required headings, call to action, house rules.

If the reader is unknown, ask once who the piece is for. If the brief is missing, go without it and say so in one line of the scorecard.

## Step 1: Pick or Build the Profile

A profile describes one reader with the traits in `references/trait-key.md`.

The profiles in `profiles/` are archetypes. Each one describes a reader by their situation (in a hurry and needing a destination, deciding for someone else, comparing options), not by an industry, so one archetype covers many niches.

- List `profiles/` and pick the archetype whose situation matches the reader. A profile the user saved for this exact audience wins over an archetype.
- Specialize the archetype for the piece: fill in the niche's Terms, Needs, Pain points, Objections, Proof and Leaves knowing from the user's description, the brief, and the brand's own site. `profiles/examples/emergency-dental-patient.md` shows an archetype specialized this way.
- If no archetype fits, build a profile from `profiles/_template.md`.
- Fill every trait. Mark a trait "assumed" if you inferred it and did not get it from the user, the brief, or a source you opened.
- Name the archetype in the scorecard and list the traits you specialized or adjusted.
- A profile with two modes (for example, emergency and planned): use the mode the piece is written for.
- The brief and the user's rules override any profile value.

Show a built or adjusted profile to the user in the scorecard, so they can correct it and save it for next time.

## Step 2: Cold Read

Read the whole piece once, top to bottom, as that person: on their device, inside their time budget, in their scan pattern. Do not look at the brief or any style rules during this read.

Log every point where the reader would:

- **Stall:** need a second read.
- **Skim past:** find nothing for them.
- **Flinch:** lose some trust.
- **Stop:** leave the page.
- **Miss something:** reach the end with a question still open, or with a Need from the profile unmet.
- **Feel unseen:** find none of their Pain points on the page, or find one described in words they would not use.
- **Tune out:** meet the same construction again, such as a statistic presented the same way as the last one.
- **Lose the thread:** reach a sentence that does not follow from the sentence right before it, so the reader has to supply the link.

For Lose the thread, read each paragraph one sentence pair at a time. Log every break as the pair: the sentence before, then the sentence that does not follow.

**Warrant check.** On every pair where the second sentence does follow from the first, ask how the reader gets from one to the other, and name the general rule that makes the step work (the warrant). Then check that rule against the profile's Knows and Terms.

- **No rule:** the two sentences only share a topic. Log the pair.
- **Rule the profile does not hold:** log the pair and write the missing rule in the entry. A connective on the page ("so", "because") does not clear the pair, since it names the logic without stating the rule behind it.
- **Rule the profile holds:** the pair passes. An expert reader does not need the rule spelled out.

Quote the passage for each log entry.

## Step 2b: Level, Needs and Pain Point Checks

Run these three checks after the cold read. Their results feed the tests in Step 3.

**CEFR level check.** Check the draft against the profile's CEFR level with `references/cefr-check.md`.

1. Run `python scripts/cefr_check.py <draft file> --level <A2|B1|B2|C1>` when code can run. It lists the sentences over the working length limit for that level, the share of long words, and a reading grade.
2. Read each flagged sentence, then scan the whole draft for the items a script cannot see: idioms, phrasal verbs, culture-bound references, stacked clauses, passives, and abstract nouns above the level.
3. Log each problem as a quoted sentence with the reason. A draft above the profile's level by one band or more is an Ease FAIL.

**Needs check.** List each Need in the profile. Beside each one, quote the passage that meets it, or write "not met". Also note where it is met: a Need this reader has on arrival must be met inside their Time budget and Scan pattern, not at the bottom of the page.

**Pain point check.** List each Pain point in the profile. Beside each one, quote where the draft names it and where the draft resolves it, or write "not named" or "not resolved". A pain point counts as named only if the draft uses words this reader would use for it. A draft that states a pain point as a fact about this one reader's life ("You have been putting this off for months") fails Reader fit, so name the pain as a possibility or a common situation instead.

## Step 3: Grade Five Tests

Each test is PASS or FAIL. Any FAIL fails the piece.

1. **Actionability.** At the end, the reader can name what to do and has every fact needed to do it. Check against the profile's Leaves knowing and the Needs check. FAIL if an item is missing or vague, a Need is "not met", or either arrives only after the call to action.
2. **Ease.** No sentence needs a second read for this reader, and each section makes its point within its first two sentences. Check against the CEFR level check, Grade, Terms, Time and Scan. FAIL if the draft reads one CEFR band or more above the profile, a to-gloss term appears unexplained, a sentence runs past the comfort grade, or a reader in the profile's scan pattern would miss the point (a price buried mid-paragraph for a reader who scans for prices).
3. **Reader fit.** The piece answers the questions this reader brings, at their level, in a tone they trust. Check the Pain point check, Objections, Mood, Proof and Tone. FAIL if a pain point is "not named" or "not resolved", a top objection goes unanswered, the proof is the wrong kind for the profile, the tone breaks the profile's tolerance, or a sentence states as fact something about the reader's situation that the writer cannot know.
4. **Uniqueness.** Every section has at least one specific that a generic page would not have: a fact about this business, a local detail, a number, a process step, a named person. Swap test: put a competitor's name in place of the brand's. FAIL any section that still reads true.
5. **Flow.** The reader never flinches, tunes out, or loses the thread. Grade the sentence-to-sentence links first, from the Lose the thread entries. One unbridged pair fails the piece. A Flow PASS needs a log that shows every paragraph was read pair by pair; with no such log, Flow is FAIL. Also FAIL on a point forced in where it does not belong, a statistic that is there for its own sake, anything on the profile's Flinches list, and repetition across sections:
    - **Stat shape:** two sections present their statistic in the same sentence shape.
    - **Audience frames:** "For buyers," "For parents," or any "For [audience]," opener more than once in the piece.
    - **Openers:** the same sentence opener, connective, or hand-off phrase in three or more sections, or in two sections in a row.
    - **Labels:** a repeated label such as "By our math" used twice.

Every FAIL quotes the passage and names the trait it breaks. Every PASS gets one line on why.

## Step 4: Rewrite What Failed

- Rewrite only passages tied to a FAIL. Every other word stays as written.
- Write each fix for the profile: its terms, its proof, its Leaves knowing, its tone.
- Write each fix at the profile's CEFR level. `references/cefr-check.md` lists what to change for each level.
- Meet an unmet Need where the reader will find it. Name a missing pain point in the reader's own words, then show how the piece resolves it.
- A fix must not create repetition. Before writing a fix, read how the sections before and after it present their statistic and open their sentences, then use a different shape.
- Keep the brief, if there is one: title, keywords, required headings, word count range, and the position of the call to action.
- Keep the writer's voice. Match the sentence length, formality and vocabulary of the passages that passed.
- Add no new facts. A missing fact comes from the brief, the brand's own site, or a source you open and read. Otherwise list it as a question for the user.
- Fix a broken pair by putting the link on the page: a connective, the subject named again, or a new sentence order. Do not delete the sentence that holds the connection.
- When the break is a missing warrant, write the rule into the copy as its own clause or sentence. A connective alone does not repair it. Add no rule the profile already holds, since it reads as padding to that reader.

## Step 5: Gate (Optional)

If the user has a style guide, a linter, or another writing skill, run it on the revised draft now. Anything it fails goes back to Step 4.

After each fix, run the CEFR level check on the changed passages and grade the five tests again on them. Loop until all five pass and the user's own checks are clean. After three loops, stop and report what still fails.

Then read again, pair by pair, every paragraph that a fix or a word-count trim touched. A trim removes facts or whole sentences, never connectives.

With no style guide or linter, skip the gate and say so in the scorecard.

## Step 6: Deliver

1. **The scorecard**, in the reply:
    - The profile used, plus any traits you assumed or adjusted.
    - A table: Test, Result, Evidence (quoted), Fixed.
    - The CEFR result: the profile's level, the level the draft reads at, and the sentences that were over.
    - A Needs and Pain points table: Item, Met or Named, Where (quoted), Fixed.
    - The weakest passages, ranked by how much they hurt the read (five at most), each quoted with the trait it broke.
    - Questions about missing facts, if any.
2. **The revised draft**, as a file named after the original with `-cold-read` added. If every test passed on the cold read, deliver the scorecard only.

## Adding Profiles

To save a specialized profile, copy `profiles/_template.md`, name the file after the reader (`first-time-home-buyer.md`), note the archetype it is based on, and fill every trait. Base the values on research, customer interviews, analytics, or support tickets where the user has them. `references/trait-key.md` explains each trait and which test uses it.

The archetypes in `profiles/` are general sketches. Check them against the user's real audience before relying on them.
