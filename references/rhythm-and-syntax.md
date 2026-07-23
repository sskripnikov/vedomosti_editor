# Rhythm And Syntax

These targets are based on corpus-level measurements and should be treated as
diagnostics, not rigid rules.

## Sentence Length

Target:

- average sentence length: 13-16 words;
- median sentence length: around 13 words;
- hard ceiling: 30 words;
- 90th percentile: roughly 24-30 words.

Long sentences are allowed when they build a clear chain. Nested clauses should
not pile up. If a sentence contains more than one level of subordination, split
it.

## Variation

The rhythm should alternate between longer explanation and short conclusion.

Target:

- visible length change every 4-5 sentences;
- after a dense explanatory block, add a short sentence of up to 8 words;
- avoid several same-length sentences in a row.

Short sentences are not decorative pauses. They carry judgment, consequence, or
turn.

## Paragraphs

Target:

- 2-5 sentences per paragraph;
- 350-500 characters on average;
- split paragraphs longer than 600 characters;
- every third or fourth paragraph may be a one-line pivot or conclusion.

A paragraph is a unit of argument. It should not contain two separate moves.

## Ending

Target:

- final sentence should be shorter than the text average;
- final 1-2 sentences should be cut aggressively;
- aim for 11 words or fewer in the last sentence when possible.

The ending should not summarize. It should turn, tighten, or leave a quotable
consequence.

## Punctuation

Use punctuation as structure:

- colon introduces a list, figure, quote, or calculation;
- dash creates a turn or quick conclusion;
- parentheses are for brief aside only;
- semicolon usually signals that the sentence should be split;
- questions should be rare and placed where the argument may be contested.

## Diagnostics

Run:

```bash
python scripts/text_metrics.py path/to/text.md
```

The script reports sentence length, median, maximum, variation coefficient,
paragraph length, punctuation density, and final sentence length. Treat `warn`
as a revision cue, not as an automatic failure.
