---
name: check-engineering-language
description: Draft or review engineering English against project terminology, SysML term bindings or selected controlled-English rules.
---

Use [approved terms](../../docs/meaning-context.md) and name the responsible actor in language the reader understands. Keep English authoritative. Preserve quotations, notes, identifiers and interface labels verbatim.

Compare each edit with the original [actor and intent](references/concept-roles-and-intent.md), including modality, negation, conditions, values and units. Leave consequential ambiguities open. Refer changes in meaning to the engineer.

- **SysML.** Keep scoped concept IDs and native bindings. Follow the [profile and repair contract](references/controlled-english.md#run-and-repair) when source text changes. Locally run `python3 <skill-dir>/scripts/cse.py check MODEL.sysml --profile MODEL.english.json`. Draft checks discover sibling profiles. An absent profile leaves language unchecked.
- **Documents.** Check the final extracted text, including tables, captions and labels. For [selected word limits](../../docs/prose-checks.md), run `python3 <skill-dir>/../../scripts/prose.py REPORT.txt --kind description --sentence-words LIMIT` locally. Use `--kind procedure` for instructions. Select only the agreed budgets from `--sentence-words`, `--paragraph-words` and `--document-words`.

For hosted checks, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text. Give `check_engineering_prose` at least one agreed limit from `sentence_words`, `paragraph_words` and `document_words`. Omit unselected limits.

Rerun affected checks after repairs. Tie remaining findings to phrases, IDs and rules. Identify extraction gaps and unchecked meaning. Selected checks cannot establish full STE conformity.
