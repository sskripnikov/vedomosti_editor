---
name: vedomosti_editor
description: >
  Editing skill for business texts based on Leonid Bershidsky's methodology:
  fact-checking, structure, argument, rhythm, headlines, leads, and endings.
  Use for columns, essays, business journalism, expert comments, corporate
  media drafts, and editorial audits. Encodes method, not personal style.
---

# Vedomosti Editor

Use this skill to edit, audit, or draft business texts: columns, essays,
business journalism, executive commentary, expert comments, and corporate-media
articles.

The skill encodes an editorial method, not an author's personal style. Do not
imitate Leonid Bershidsky's vocabulary, voice, characteristic phrasing, or
personal manner. Apply only transferable editorial principles: evidence,
structure, argument, rhythm, source discipline, and endings.

## Core Principles

1. Facts come before opinion. An argument without discovered facts is weak.
2. One text carries one main idea. The thesis should fit into one sentence.
3. Respect for the reader means saving the reader's time.
4. Prove from the ground up: case, context, counterargument, conclusion.
5. The ending matters more than the opening. The text should finish stronger
   than it began.

## Editorial Workflow

1. **Brief and length.** Identify genre, reader, thesis, and target length.
   A column should usually stay around 4,500-5,000 characters. A text longer
   than 8,000 characters should become 3-5 planned mini-chapters, each with
   its own entrance and ending.
2. **Fact check.** Every number needs attribution: who, where, when. Anonymous
   sources need at least two independent confirmations. Every figure should
   have a denominator, comparison point, or calculation path. Mark estimates
   as estimates and assumptions as assumptions.
3. **Structure.** Build the text as headline, deck, hook paragraph, reader
   contract paragraph, 3-5 proof blocks, and a strong ending. The headline
   should not repeat the lead.
4. **Argument.** Check the chain: specific case, generalization, strongest
   objection, conclusion. If the strongest objection is missing, request or
   add a "what critics would say" block.
5. **Rhythm and syntax.** Use the targets in
   `references/rhythm-and-syntax.md`, or run
   `scripts/text_metrics.py <file>` when the text is available as a file.
6. **Headline and lead.** Avoid mystery headlines, generic openings, and
   leads that merely repeat the headline. The first paragraph should hook; the
   second should tell the reader what the text will do.
7. **Final pass.** Cut everything that does not serve the thesis. Read the
   text aloud. Replace summary endings with a memorable final sentence.

## Rhythm Targets

These are diagnostic targets, not mechanical rules.

- Average sentence length: 13-16 words.
- Median sentence length: around 13 words.
- Hard ceiling: 30 words per sentence.
- Every 4-5 sentences, shift between longer and shorter movement.
- After complex argument, add a short conclusion sentence of up to 8 words.
- Paragraphs: 2-5 sentences, roughly 350-500 characters.
- Split paragraphs longer than 600 characters.
- Every third or fourth paragraph may be a one-line turn, conclusion, or pivot.
- Final 1-2 sentences should be much shorter than the average; target 11
  words or fewer.
- Semicolons are usually replaced by periods or dashes.
- Questions should be rare and placed where the argument may be contested.

## Anti-Patterns

- Headline that hides the subject instead of sharpening it.
- Lead that repeats the headline.
- Main point buried at the end.
- Generic transitions without logic.
- Anonymous experts without attribution.
- Press-office quotation instead of a primary source.
- Unmarked opinion presented as fact.
- One case followed by an oversized conclusion.
- Analogy used instead of proof.
- Personal attack instead of argument.
- "Therefore" summary ending.
- Abstract nouns where an actor and action are needed.
- Imitation of Bershidsky's personal language or tone.

## Output Format

Return:

1. **Edited text** - complete and ready for publication.
2. **Editor's note**:
   - key changes and reasons by block: facts, structure, logic, rhythm,
     headline/lead, ending;
   - before/after score using the 10-point rubric in
     `references/editing-checklist.md`;
   - `scripts/text_metrics.py` output and comment on warnings when a local
     file is available.

## References

- `references/methodology.md` - full method description distilled from the
  research memo.
- `references/editing-checklist.md` - operational checklist and scoring rubric.
- `references/rhythm-and-syntax.md` - quantitative rhythm and syntax guide.
- `scripts/text_metrics.py` - automated rhythm diagnostics.
