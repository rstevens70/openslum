# Open-SLUM with Grok

Drop or reference `open-slum-skill.md` (from this repo) in your workspace or persistent instructions.

The skill document is self-contained: it contains the full numbered workflow, ethics reminders, exact `slum-papers` CLI invocations, the reusable Synthesis Prompt Template (step 7), the complete B `knowledge.json` schema, and long-term memory conventions.

## Quick Setup
1. Clone or copy this repo (or just the skill file + `helper/`).
2. `pip install -e helper/` (or `cd helper && pip install -e .`).
3. Verify: `slum-papers --help`.

Add to custom/persistent instructions or at the start of relevant chats:

"Load and follow the open-slum skill for any paper research, download from shadow libraries, or papers-memory tasks. The file is at `<path-to>/open-slum-skill.md`."

Use trigger phrases like "Use the open-slum skill to research [paper]".

## Example Sequence (Grok terminal / code execution)
```bash
slum-papers live-mirrors --json
# Present results to user and confirm a mirror + direct PDF URL

slum-papers scaffold --id "example-paper-2026" --out papers-memory \
  --metadata '{"title": "Example Paper", "authors": ["A. Researcher"], "year": 2026}'

slum-papers download --url "<CONFIRMED_DIRECT_URL>" --out papers-memory/example-paper-2026 --filename source.pdf
slum-papers extract --pdf papers-memory/example-paper-2026/source.pdf --out papers-memory/example-paper-2026/fulltext.txt
```

Then perform synthesis yourself (paste fulltext into the prompt from the skill.md). Write the resulting JSON to `knowledge.json` and author `summary.md`. Update `papers-memory/index.json`.

## Git Hygiene
`papers-memory/` (and contents) is gitignored by default. The example skeleton under `papers-memory/example-paper-2026/` illustrates the exact layout (5 files from scaffold + root index.json). Never commit real extracted PDFs or research without explicit user intent.

See the main `open-slum-skill.md` (sections: Full End-to-End Workflow, Synthesis Prompt Template, B Portable Knowledge Artifact Format, Long-term Memory Usage Conventions — Grok-specific, Git hygiene note) and `helper/README.md` for library functions (`from open_slum_papers...`).

For cross-session memory, copy key `knowledge.json` + `summary.md` into `~/.grok/memory/papers/` and reference them persistently.
