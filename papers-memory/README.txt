# papers-memory/ — Example Skeleton + Runtime Directory

This directory contains portable B-style knowledge artifacts produced by the open-slum skill + helper.

## Example
`example-paper-2026/` is a committed skeleton (for illustration of the exact layout and file formats).
It was produced using `slum-papers scaffold` (see tests and artifact.py for exact creation logic).

## Runtime Use
- Real artifacts you create live here (or a copy/symlink you maintain).
- The entire `papers-memory/` tree is listed in the repository root `.gitignore`.
- Synthesized knowledge can be committed if desired by the user (e.g. valuable public-domain or your own notes), but new research is excluded by default to avoid accidentally committing large PDFs or copyrighted extracts.
- To add your own: run the workflow in `open-slum-skill.md`; the helper and agent maintain `index.json` + per-paper files.
- Future agents load via `index.json` then the per-id `knowledge.json` + `summary.md` + `fulltext.txt` excerpts.

See `open-slum-skill.md` (## B Portable Knowledge Artifact Format) for the full schema, layout, and per-agent memory loading instructions (Grok, Claude, Cursor, etc.).

Do not put real research papers here in the committed skeleton. This example uses only a fictional placeholder.
