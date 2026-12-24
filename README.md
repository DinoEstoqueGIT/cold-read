# Cold Read

A skill for Claude that reads a finished draft as its target reader, grades it on five pass/fail tests, and rewrites only the passages that failed.

Style guides check copy from the writer's side. Cold Read asks a different question: can the person this piece is for read it once, trust it, and act on it?

## The Five Tests

- **Actionability:** the reader finishes knowing what to do and has the facts to do it.
- **Ease:** no sentence needs a second read for this reader.
- **Reader fit:** the piece answers this reader's doubts, with proof and a tone they trust.
- **Uniqueness:** each section says something a competitor's page could not.
- **Flow:** every sentence follows from the one before it, and the logic behind each step is on the page for a reader who does not already know it.

It also runs three supporting checks:

- **CEFR level:** whether the language sits at the reader's level, with a script that flags the sentences that run over.
- **Needs:** whether each thing the reader came for is on the page, where they will find it.
- **Pain points:** whether the draft names the reader's problem in their words and resolves it.

## Install

**Claude apps:** download `cold-read.skill` from this repo and add it as a skill in your Claude settings, if your plan and organization allow custom skills.

**Claude Code:** copy the `cold-read` folder into `~/.claude/skills/` (or `.claude/skills/` inside a project).

## Use

Share a draft and say who it is for:

> /cold-read this post. The reader is a first-time home buyer.

The skill picks the archetype that matches your reader's situation, then fills in the details of your niche from your description. You get a scorecard with quoted evidence for each test and a revised draft with only the failed passages changed.

See `cold-read/examples/worked-example.md` for a short run.

## Reader Profiles

A profile describes one reader across 25 traits, such as reading level, scan pattern, needs, pain points, and what makes them lose trust. `cold-read/references/trait-key.md` explains each trait.

Six archetypes are included. Each describes a reader by situation, so it works across industries:

| Archetype | The reader |
| --- | --- |
| Urgent Help Seeker | Needs quick information, the steps to take, and where to go. |
| Decision-Maker for Someone Else | Is choosing for a parent, child or other dependant. |
| Opportunity Weigher | Is deciding whether to apply for a job, course or program. |
| Busy Professional | Meets the piece in a feed or inbox between tasks. |
| Cautious Comparer | Is comparing options before a planned purchase. |
| Skeptical Expert | Knows the field and checks every claim. |

The archetypes are general sketches, so check them against your own audience. `cold-read/profiles/examples/emergency-dental-patient.md` shows one specialized for a niche. To save your own, copy `cold-read/profiles/_template.md` and fill every trait from research, customer interviews, analytics, or support tickets.

## Your Own Style Rules

Cold Read has no house style. If you have a style guide, a linter, or another writing skill, Step 5 runs it on the revised draft.

## License

MIT
