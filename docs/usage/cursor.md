# Open-SLUM with Cursor (and similar: Windsurf, Continue.dev, VS Code agents)

Cursor (and compatible editors) can use the skill via rules, context, or @-references.

## Setup
1. Copy/reference `open-slum-skill.md` at the workspace root (or put in `.cursor/rules/` or equivalent).
2. From repo root: `pip install -e helper/`.
3. In `.cursor/rules` (or your rules file) add:

```
Always consult open-slum-skill.md (and maintain papers-memory/ per its instructions) for any request involving research papers, shadow libraries, Anna's Archive, LibGen, open-slum.org, or durable B knowledge artifacts.
```

Add `open-slum-skill.md` and the `papers-memory/` dir to workspace context / "attached files" when relevant.

## One or Two Copy-Paste Flows
Use Cursor's terminal / composer:

```bash
slum-papers live-mirrors --json
# (use the output + user confirmation for a direct PDF link)

slum-papers scaffold --id "example-paper-2026" --out papers-memory --metadata '{"title":"Demo Paper 2026","authors":["Researcher A"],"year":2026}'
slum-papers download --url "<user-confirmed-direct-pdf-url>" --out papers-memory/example-paper-2026 --filename source.pdf
slum-papers extract --pdf papers-memory/example-paper-2026/source.pdf --out papers-memory/example-paper-2026/fulltext.txt
```

In composer: "Follow the open-slum skill step 7: read the fulltext, apply the exact Synthesis Prompt Template, write the knowledge.json and a good summary.md. Then update papers-memory/index.json."

The agent (Cursor) always owns synthesis, reasoning, and writing the rich fields. The helper (`slum-papers` or the Python library) is used only for the mechanical mirror/download/extract/scaffold steps.

## Artifact Layout & Hygiene
See the skeleton at `papers-memory/example-paper-2026/` (plus root `index.json`):
- The five files: `metadata.json`, `knowledge.json` (exact B_SCHEMA skeleton), `summary.md`, `fulltext.txt`, `provenance.json`.
- `source.pdf` is optional (large; usually ignored).

`papers-memory/` is listed in `.gitignore` at repo root — real user artifacts stay out of accidental commits. The example is for discovering the exact B format.

Full details (workflow 1-10, synthesis prompt, schema, memory loading for any agent, disclaimers): **read `open-slum-skill.md`**.

Helper reference + more CLI/lib: `helper/README.md`.

The skill works identically for other editor agents: drop the .md, install the helper, follow the documented rules.
