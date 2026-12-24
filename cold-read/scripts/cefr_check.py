#!/usr/bin/env python3
"""Flag sentences over the working length limits for a CEFR level.

Usage: python cefr_check.py draft.md --level B1

The limits are working limits for the cold-read skill, not official CEFR
figures. See references/cefr-check.md.
"""
import argparse
import re
import sys

LIMITS = {  # level: (average words, longest sentence, long-word share)
    "A2": (10, 15, 0.08),
    "B1": (14, 20, 0.12),
    "B2": (18, 28, 0.18),
    "C1": (24, 35, 1.00),
}
ORDER = ["A2", "B1", "B2", "C1"]


def clean(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)        # code blocks
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)          # images
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)       # links
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("|") or line.startswith("#"):
            continue                                           # tables, headings
        line = re.sub(r"^([-*+]|\d+\.)\s+", "", line)
        line = re.sub(r"[*_`>]", "", line)
        lines.append(line)
    return lines


def sentences(lines):
    out = []
    for line in lines:
        for part in re.split(r"(?<=[.!?])\s+(?=[\"'A-Z0-9])", line):
            if re.search(r"[A-Za-z]", part):
                out.append(part.strip())
    return out


def words(sentence):
    return re.findall(r"[A-Za-z][A-Za-z'’-]*", sentence)


def syllables(word):
    word = word.lower()
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and not word.endswith(("le", "ee")) and count > 1:
        count -= 1
    return max(count, 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--level", default="B1", choices=ORDER)
    args = parser.parse_args()

    with open(args.file, encoding="utf-8-sig") as handle:
        sents = sentences(clean(handle.read()))
    if not sents:
        sys.exit("No sentences found.")

    counts = [len(words(s)) for s in sents]
    all_words = [w for s in sents for w in words(s)]
    average = sum(counts) / len(counts)
    long_share = sum(len(w) >= 9 for w in all_words) / len(all_words)
    grade = (0.39 * average
             + 11.8 * sum(syllables(w) for w in all_words) / len(all_words)
             - 15.59)

    avg_limit, max_limit, long_limit = LIMITS[args.level]
    over = [(n, s) for n, s in zip(counts, sents) if n > max_limit]

    reads_at = "above C1 limits"
    for level in ORDER:
        a, m, l = LIMITS[level]
        share_over = sum(n > m for n in counts) / len(counts)
        if average <= a and long_share <= l and share_over <= 0.10:
            reads_at = level
            break

    print(f"Target level: {args.level}")
    print(f"Reads at (by these measures): {reads_at}")
    print(f"Sentences: {len(sents)}")
    print(f"Average sentence: {average:.1f} words (limit {avg_limit})")
    print(f"Long words (9+ letters): {long_share:.0%} (limit {long_limit:.0%})")
    print(f"Flesch-Kincaid grade: {grade:.1f}")
    print(f"Sentences over {max_limit} words: {len(over)}")
    for n, s in over:
        print(f"  [{n}] {s}")
    print("\nA script cannot see idioms, phrasal verbs, or unexplained terms.")
    print("Read for those by hand with references/cefr-check.md.")


if __name__ == "__main__":
    main()
