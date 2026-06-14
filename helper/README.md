# open-slum-papers

Tiny portable helper for open-slum.org mirror discovery, paper search/download, extraction, and B-artifact scaffolding.

This is the companion Python package (CLI + library) for the open-slum skill.

- Zero superpowers / special frameworks at runtime.
- Install: `pip install -e .` (run from the `helper/` directory).
- Use via `slum-papers` CLI or `import open_slum_papers`.

See the skill document and design specs in the parent repo for full usage and workflow.

## End-to-end integration smoke (with installed helper)

After `pip install -e .` (run from the `helper/` directory) or `pip install -e helper` (from repo root), the `slum-papers` command is on PATH and `__version__` is cleanly exposed:

```bash
slum-papers --help
python3 -c "import open_slum_papers; print(open_slum_papers.__version__)"
```

Simple smoke of the skill end-to-end flow using the installed helper (live-mirrors → scaffold → download → extract; the agent/model performs synthesis using the prompt/template from `open-slum-skill.md` to populate `knowledge.json` etc.):

```bash
# Discover mirrors (JSON or pretty; falls back offline)
slum-papers live-mirrors --json

# Scaffold B-artifact skeleton (no network)
slum-papers scaffold --id "smoke-test-2026" --out /tmp/smoke-papers \
  --metadata '{"title": "Smoke Test Paper", "year": 2026}'

# Download (example uses a tiny public test PDF; in real flow use a confirmed direct URL from a live mirror)
slum-papers download --url "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf" \
  --out /tmp/smoke-papers/smoke-test-2026 --filename source.pdf

# Extract text
slum-papers extract --pdf /tmp/smoke-papers/smoke-test-2026/source.pdf \
  --out /tmp/smoke-papers/smoke-test-2026/fulltext.txt

# Agent step (per open-slum-skill.md): apply Synthesis Prompt to fulltext.txt, write knowledge.json + summary.md + update provenance + index.json.
# See papers-memory/example-paper-2026/ for the resulting portable B-artifact layout.
```

Alternative (no console script in PATH): `PYTHONPATH=helper/src python3 -m open_slum_papers.cli scaffold ...`

The helper performs only mechanical actions. Full workflow, checkpoints, exact B schema, and per-agent instructions live in the skill document.
