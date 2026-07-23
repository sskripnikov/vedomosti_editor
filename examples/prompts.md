# Example Prompts

## Full Edit

```text
Edit the text below using the Vedomosti Editor skill.

Return:
1. the full edited text ready for publication;
2. an editor's note explaining changes to facts, structure, logic, rhythm,
   headline/lead, and ending;
3. before/after scores using the 10-point rubric.

Text:
[paste draft]
```

## Editorial Audit Only

```text
Audit this draft using the Vedomosti Editor skill. Do not rewrite it yet.

Check facts, source attribution, thesis, structure, argument, counterargument,
rhythm, headline, lead, and ending. Return a prioritized revision plan and a
10-point score by block.
```

## Business Column Draft

```text
Draft a 4,500-5,000 character business column using the Vedomosti Editor method.

Brief:
- topic:
- audience:
- thesis:
- known facts:
- sources:
- strongest counterargument:

Do not invent facts. Mark all assumptions and places where additional reporting
is needed.
```

## Metrics Check

```text
Run the rhythm metrics script on this local file and interpret the warnings:

python scripts/text_metrics.py draft.md
```
