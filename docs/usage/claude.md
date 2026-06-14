# Open-SLUM with Claude

Place `open-slum-skill.md` in your project root or add it via "Add to project knowledge" / custom instructions.

The skill is the single source of truth for the portable workflow. It encodes triggers, the 10-step process, helper commands, synthesis instructions (the exact prompt + schema), and how to load artifacts as durable memory.

## Setup
- Ensure the repo (skill.md + `helper/`) is in the project or accessible.
- Install once: `pip install -e helper/` (from the openslum root).
- In project knowledge or custom instructions, reference the skill file and the `papers-memory/` directory explicitly.

Recommended rule to add:

"Consult open-slum-skill.md (and papers-memory/index.json + artifacts) for all shadow-library / paper research / SLUM tasks."

Use @-references for the skill and for memory artifacts (e.g. `@papers-memory/example-paper-2026/knowledge.json`).

## Tailored Example
```bash
# In Claude's terminal tool or your local shell
slum-papers live-mirrors --json

slum-papers scaffold --id "example-paper-2026" --out papers-memory
slum-papers download --url "https://<confirmed-direct-pdf>" --out papers-memory/example-paper-2026
slum-papers extract --pdf papers-memory/example-paper-2026/source.pdf --out papers-memory/example-paper-2026/fulltext.txt
```

Claude performs the rich synthesis (read the fulltext, follow the Synthesis Prompt Template verbatim from the skill, output only the JSON, then write companion `summary.md`). Update the root `index.json` yourself or via instructions.

## Long-term / Project Memory
- Add the whole `papers-memory/` folder (and the skill) to Project Knowledge.
- Use `@papers-memory/.../knowledge.json` and `@.../summary.md` in prompts.
- The universal memory rule (in the skill) tells any future Claude: "Before answering research questions, first check papers-memory/index.json..."

`papers-memory/` is gitignored (see root `.gitignore`). The `example-paper-2026/` skeleton (committed for illustration) shows the exact 5 files + what `scaffold_artifact` produces.

Reference:
- Primary: `open-slum-skill.md` (full workflow, prompt, B schema, per-agent memory section, ethics).
- Helper details + CLI: `helper/README.md` (and the `slum-papers` commands documented in the skill).

See also `docs/usage/grok.md` and `docs/usage/cursor.md` for similar notes.
