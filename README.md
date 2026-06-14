# Portable Open-SLUM Research Skill + tiny helper

A self-contained, framework-agnostic skill (`open-slum-skill.md`) plus a minimal Python helper package for discovering live mirrors via https://open-slum.org/, downloading papers from shadow libraries (Anna's Archive / LibGen focus), extracting text, synthesizing rich structured knowledge, and persisting it as portable file-based B artifacts for long-term cross-session / cross-model memory.

## What it does

The skill tells any capable LLM coding agent (Grok, Claude, Cursor, Codex, terminal agents, etc.) exactly how to orchestrate reliable paper research using the tiny `slum-papers` helper **only** for mechanical steps (live mirror discovery, direct PDF downloads, text extraction, initial directory scaffolding). The agent itself always performs the high-quality synthesis, field population, summarization, and indexing into durable memory. Everything lives in ordinary files under `papers-memory/<id>/` (plus a root index) that survive model switches, context resets, and sessions. No special frameworks, MCP servers, or runtime "superpowers" are required at use time.

Success looks like a complete, queryable `knowledge.json` (plus `summary.md`, `fulltext.txt`, etc.) that future agents can discover via `index.json` and load without re-researching the paper.

## Quick Start

```bash
# 1. Install the helper (from repo root)
pip install -e helper/
# Verify
slum-papers --help

# 2. Copy or reference the portable skill in your agent instructions / workspace
#    (open-slum-skill.md is the primary deliverable — agents read it directly)
```

End-to-end example command sequence (an agent or human can run this; see the skill for the full 10-step workflow, user-in-the-loop checkpoints, synthesis prompt, and exact B schema):

```bash
# Discover current live mirrors (Anna's Archive, LibGen, etc.)
slum-papers live-mirrors --json

# Scaffold the B artifact skeleton early (use a stable id/slug; seed optional metadata)
slum-papers scaffold --id "example-paper-2026" --out papers-memory \
  --metadata '{"title": "Example Research Paper", "authors": ["A. Researcher"], "year": 2026, "doi": "10.5555/example-paper-2026"}'

# (Obtain a direct PDF URL from a live mirror — always confirm with the user)
slum-papers download --url "<CONFIRMED_DIRECT_PDF_URL>" \
  --out papers-memory/example-paper-2026 --filename source.pdf

# Extract text
slum-papers extract --pdf papers-memory/example-paper-2026/source.pdf \
  --out papers-memory/example-paper-2026/fulltext.txt

# Then (the agent/model): read fulltext.txt, apply the Synthesis Prompt Template
# from open-slum-skill.md (substitute the text), write the resulting knowledge.json
# (exact schema), author summary.md, update provenance, and append to papers-memory/index.json.
# See the example skeleton at papers-memory/example-paper-2026/ and the root index.json.
```

Alternative no-install invocation (after ensuring the package is importable):

```bash
PYTHONPATH=helper/src python3 -m open_slum_papers.cli --help
```

## The Skill

The primary artifact is the single self-contained Markdown file:

- [`open-slum-skill.md`](./open-slum-skill.md) — full purpose, triggers, 10-step workflow, exact helper commands, the reusable Synthesis Prompt Template, complete B schema, per-agent memory loading instructions (Grok / Claude / Cursor / others), error handling, ethics/legal disclaimers, scope, and install notes.

Any agent that can read files and run terminal (or Python) commands can follow it end-to-end.

## The Helper

Tiny companion package (CLI + importable library) that performs only the reliable, non-hallucinated mechanical actions. Zero superpowers / special frameworks.

- See [`helper/README.md`](./helper/README.md)
- Install as shown in Quick Start (`pip install -e helper/`).
- CLI: `slum-papers`
  - `live-mirrors [--json]`
  - `extract --pdf <path> [--out <file>]`
  - `download --url <direct-pdf-url> --out <dir> [--filename source.pdf]`
  - `scaffold --id <paper-id-or-slug> --out papers-memory [--metadata '{"title":...}']`
- Library usage (for agents with code execution):

  ```python
  from open_slum_papers.mirrors import get_live_mirrors
  from open_slum_papers.artifact import scaffold_artifact
  # ... similarly for download_pdf, extract_text
  ```

Full command reference, output shapes, and error behavior are documented inside the skill (section "Exact Helper Commands").

## B Artifacts

All output follows the approved portable B format (plain files, no proprietary lock-in):

- `papers-memory/index.json` — lightweight discovery list at the root.
- `papers-memory/<id>/` (id = stable slug/DOI-with-dashes/etc.):
  - `metadata.json`
  - `knowledge.json` — the primary rich structured record (exact schema with `core`, `contributions`, `methods`, `findings`, `limitations`, `implications`, `citations`, `keywords`, `suggested_queries`, `synthesis_notes`)
  - `summary.md` — human-readable 1-2 page executive summary
  - `fulltext.txt` — extracted text (for verification / RAG fallback)
  - `provenance.json` — mirror(s), timestamps, download details
  - `source.pdf` (optional, large, often ignored)

See the exact schema, field guidance, recommended layout, and what `scaffold` creates in the **"B Portable Knowledge Artifact Format (Exact – Approved Design + Implementation)"** section of [`open-slum-skill.md`](./open-slum-skill.md).

A runnable example skeleton (fictional placeholder paper) is committed under `papers-memory/example-paper-2026/` (with root `index.json`) so you can see the exact files and structure immediately. Real artifacts live in the same tree (gitignored by default — see `.gitignore`).

## Contributing / License

This is a narrow, focused deliverable (skill + tiny helper) after the approved design. Issues, PRs, and improvements that stay within the documented scope (Anna's/LibGen focus, no heavy automation, strong user-in-the-loop and disclaimers) are welcome.

See the design notes under `docs/superpowers/`. The skill and helper are versioned together (currently 0.1.0). Ethics/legal disclaimers in the skill are mandatory on first use in a session.

For the most up-to-date usage, always start with `open-slum-skill.md` + the example skeleton + `slum-papers --help`.

## Development

This project was created using Grok Build (xAI) and the Superpowers skills framework for disciplined agentic development (brainstorming with visual companion, writing-plans, subagent-driven-development with two-stage reviews, verification-before-completion, and finishing-a-development-branch).
