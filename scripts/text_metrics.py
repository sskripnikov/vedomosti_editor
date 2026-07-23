#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rhythm metrics for business texts using the Vedomosti Editor method.

Accepts a .txt/.md file path, calculates syntax and rhythm metrics, and
compares them with the method benchmarks. Each metric receives ok/warn.

Usage:
    python text_metrics.py path/to/file.txt

Python standard library only.
"""

import re
import statistics
import sys
from pathlib import Path

# Method benchmarks; see references/rhythm-and-syntax.md.
BENCH = {
    "mean_words": (13.0, 16.0),       # average sentence length, words
    "median_words": (11.0, 15.0),     # median sentence length, words
    "max_words": 30,                  # hard ceiling, words
    "p90_words": (24.0, 30.0),        # 90th percentile sentence length
    "cv": (0.50, 0.75),               # coefficient of variation
    "short_share": (0.15, 0.35),      # share of sentences <= 8 words
    "sent_per_para": (2.0, 5.5),      # median sentences per paragraph
    "para_chars": (300.0, 600.0),     # average paragraph length, chars
    "one_sent_para": (0.15, 0.35),    # share of one-sentence paragraphs
    "q_per_100": (3.0, 8.0),          # questions per 100 sentences
    "colon_per_100": (6.0, 18.0),     # colons per 100 sentences
    "dash_per_100": (6.0, 20.0),      # dashes per 100 sentences
    "paren_per_100": (3.0, 14.0),     # parenthesis pairs per 100 sentences
    "semicolon_per_100": (0.0, 2.0),  # semicolons per 100 sentences
    "final_max_ratio": 1.0,           # final sentence shorter than average
}

WORD_RE = re.compile(r"[0-9A-Za-zА-Яа-яЁё]+(?:[-][0-9A-Za-zА-Яа-яЁё]+)*")
SENT_END_RE = re.compile(r"[.!?]+[\"»)\]]*\s+")


def split_sentences(text):
    """Split text into sentences on punctuation followed by whitespace/end."""
    text = re.sub(r"\s+", " ", text.strip())
    if not text:
        return []
    parts = SENT_END_RE.split(text)
    # Drop a trailing fragment without words.
    if parts and not WORD_RE.search(parts[-1]):
        parts = parts[:-1]
    return [p.strip() for p in parts if WORD_RE.search(p)]


def words_in(sentence):
    return WORD_RE.findall(sentence)


def percentile(values, p):
    """Nearest-rank percentile."""
    if not values:
        return 0.0
    s = sorted(values)
    k = max(1, int(round(p / 100.0 * len(s))))
    return float(s[min(k, len(s)) - 1])


def verdict(value, rng, fmt="{:.2f}"):
    lo, hi = rng
    ok = lo <= value <= hi
    return ("ok" if ok else "warn") + "  " + fmt.format(value) + \
        " (target {}-{})".format(fmt.format(lo), fmt.format(hi))


def main():
    if len(sys.argv) != 2:
        print("Usage: python text_metrics.py <file.txt|.md>")
        sys.exit(1)
    path = Path(sys.argv[1])
    if not path.is_file():
        print("File not found: {}".format(path))
        sys.exit(1)
    text = path.read_text(encoding="utf-8")

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text)
                  if WORD_RE.search(p)]
    # If there are no blank-line paragraph breaks, try single newlines.
    if len(paragraphs) <= 2:
        single = [p.strip() for p in text.split("\n") if WORD_RE.search(p)]
        if len(single) > len(paragraphs):
            paragraphs = single
    all_sentences = []
    para_sent_counts = []
    para_chars = []
    for p in paragraphs:
        sents = split_sentences(p)
        para_sent_counts.append(len(sents))
        para_chars.append(len(p))
        all_sentences.extend(sents)

    n_sent = len(all_sentences)
    if n_sent == 0:
        print("No sentences found.")
        sys.exit(1)

    lengths = [len(words_in(s)) for s in all_sentences]
    mean_len = statistics.mean(lengths)
    median_len = statistics.median(lengths)
    max_len = max(lengths)
    p90 = percentile(lengths, 90)
    stdev = statistics.pstdev(lengths)
    cv = stdev / mean_len if mean_len else 0.0
    short_share = sum(1 for x in lengths if x <= 8) / n_sent

    n_para = len(paragraphs)
    one_sent_para = sum(1 for c in para_sent_counts if c == 1) / n_para
    med_sent_para = statistics.median(para_sent_counts)
    mean_para_chars = statistics.mean(para_chars)

    q_count = sum(s.count("?") for s in all_sentences)
    colon = sum(s.count(":") for s in all_sentences)
    dash = sum(s.count("—") + s.count("–") for s in all_sentences)
    paren = sum(min(s.count("("), s.count(")")) for s in all_sentences)
    semicolon = sum(s.count(";") for s in all_sentences)

    per100 = lambda x: x / n_sent * 100.0

    final_len = lengths[-1]
    final_ratio = final_len / mean_len if mean_len else 0.0

    print("File: {}".format(path))
    print("Characters: {} | paragraphs: {} | sentences: {}".format(
        len(text), n_para, n_sent))
    print("-" * 64)

    rows = [
        ("Average sentence length, words", verdict(mean_len, BENCH["mean_words"])),
        ("Median sentence length, words", verdict(median_len, BENCH["median_words"])),
        ("Maximum sentence length, words",
         ("ok" if max_len <= BENCH["max_words"] else "warn") +
         "  {} (ceiling {})".format(max_len, BENCH["max_words"])),
        ("p90 sentence length, words", verdict(p90, BENCH["p90_words"], "{:.0f}")),
        ("Sentence length CV", verdict(cv, BENCH["cv"])),
        ("Share of sentences <= 8 words", verdict(short_share, BENCH["short_share"])),
        ("Median sentences per paragraph", verdict(med_sent_para, BENCH["sent_per_para"])),
        ("Average paragraph length, chars", verdict(mean_para_chars, BENCH["para_chars"], "{:.0f}")),
        ("Share of one-sentence paragraphs", verdict(one_sent_para, BENCH["one_sent_para"])),
        ("Questions per 100 sentences", verdict(per100(q_count), BENCH["q_per_100"])),
        ("Colons per 100 sentences", verdict(per100(colon), BENCH["colon_per_100"])),
        ("Dashes per 100 sentences", verdict(per100(dash), BENCH["dash_per_100"])),
        ("Parenthesis pairs per 100 sentences", verdict(per100(paren), BENCH["paren_per_100"])),
        ("Semicolons per 100 sentences", verdict(per100(semicolon), BENCH["semicolon_per_100"])),
        ("Final sentence length, words",
         ("ok" if final_ratio <= BENCH["final_max_ratio"] else "warn") +
         "  {} (average {:.1f}; ending should be shorter)".format(final_len, mean_len)),
    ]
    warns = 0
    for name, line in rows:
        if line.startswith("warn"):
            warns += 1
        print("{:<40} {}".format(name, line))
    print("-" * 64)
    print("Summary: {} metrics ok, {} need revision.".format(len(rows) - warns, warns))


if __name__ == "__main__":
    main()
