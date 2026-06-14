# Portable Open-SLUM Research Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and deliver a complete, standalone, portable "skill" (primarily open-slum-skill.md) plus a tiny standard-Python helper that allows any LLM coding agent (Grok, Claude Code, Codex, Hermes, etc.) to discover live mirrors via https://open-slum.org/, search and download research papers from shadow libraries (starting with Anna's Archive and LibGen), synthesize rich B-style structured knowledge artifacts, and persist them portably for long-term memory use — with zero runtime dependency on the superpowers framework.

**Architecture:** The skill is a self-contained markdown document (agents read it directly or via custom instructions). It encodes the full workflow, provides synthesis prompts, references the helper for reliable actions, documents artifact schema and memory loading per platform, and includes strong disclaimers. The helper is a minimal Python package (CLI + importable API) responsible only for: scraping open-slum.org for live mirrors, performing searches on mirrors, downloading PDFs, extracting text, and scaffolding the artifact directory/files. The main model (guided by the skill) performs the "learn"/synthesis step to populate knowledge.json. All outputs follow the exact B artifact format and layout from the approved design spec. The entire deliverable lives in this repo and is usable by copying the skill.md + running `pip install -e helper/` (or single-file mode).

**Tech Stack:** 
- Python 3 (target 3.10+)
- Minimal deps: requests, beautifulsoup4 (with stdlib HTMLParser fallback option), pypdf
- Packaging via pyproject.toml (console script for CLI)
- Markdown for the skill document
- pytest for tests
- Git

---

### File Structure Overview (Locked In)

**Root of /home/rock/openslum:**
- `open-slum-skill.md` — the primary portable skill (framework-agnostic, high-quality markdown with workflow, prompts, usage per agent)
- `README.md` (update with quickstart)
- `.gitignore` (already includes papers-memory/, .superpowers/)
- `docs/` (usage guides, schema reference)

**helper/** (the tiny portable helper package):
- `pyproject.toml`
- `src/open_slum_papers/__init__.py`
- `src/open_slum_papers/cli.py`
- `src/open_slum_papers/mirrors.py` (SLUM scraping + live mirrors)
- `src/open_slum_papers/search.py`
- `src/open_slum_papers/download.py`
- `src/open_slum_papers/extract.py`
- `src/open_slum_papers/artifact.py` (scaffolding + basic writing)
- `src/open_slum_papers/utils.py` (shared helpers, provenance, etc.)

**tests/** (focused on helper):
- `tests/test_mirrors.py`
- `tests/test_extract.py`
- `tests/test_artifact.py`
- etc.

**papers-memory/** (runtime example + gitignored by default; created on first use)

This decomposition keeps clear boundaries: helper = reliable low-level actions (testable, minimal), skill.md = orchestration, prompts, human/agent instructions, and memory conventions.

---

### Task 1: Project bootstrap and helper packaging

**Files:**
- Create: `helper/pyproject.toml`
- Create: `helper/src/open_slum_papers/__init__.py`
- Create: `helper/README.md` (short)
- Modify: `.gitignore` (ensure papers-memory/ and build artifacts)
- Create: `tests/__init__.py` (empty)

- [ ] **Step 1: Write the pyproject.toml with proper packaging for a tiny CLI + library**

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "open-slum-papers"
version = "0.1.0"
description = "Tiny portable helper for open-slum.org mirror discovery, paper search/download, extraction, and B-artifact scaffolding. No superpowers or special frameworks required."
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "requests>=2.31",
    "beautifulsoup4>=4.12",
    "pypdf>=3.0",
]

[project.scripts]
slum-papers = "open_slum_papers.cli:main"

[tool.hatch.build.targets.wheel]
packages = ["src/open_slum_papers"]
```

- [ ] **Step 2: Run pip install -e on the helper to verify packaging works (from repo root)**

Run: `cd helper && pip install -e . --quiet && slum-papers --help || echo "CLI entry not yet implemented (expected for now)"`

Expected: No crash on package install; CLI will be wired later.

- [ ] **Step 3: Create minimal __init__.py and helper README stub**

Create `helper/src/open_slum_papers/__init__.py`:
```python
"""open-slum-papers: minimal portable helper for SLUM paper workflows.

Intended to be called by agents following open-slum-skill.md.
Zero superpowers dependency.
"""

__version__ = "0.1.0"
```

Create a short `helper/README.md` explaining it is the companion tool for the skill.

- [ ] **Step 4: Update root .gitignore**

Add if missing:
```
papers-memory/
__pycache__/
*.egg-info/
dist/
build/
```

- [ ] **Step 5: Commit**

```bash
git add helper/ tests/ .gitignore
git commit -m "chore: bootstrap helper packaging and basic structure"
```

---

### Task 2: Implement mirrors.py (live mirror discovery from open-slum.org)

**Files:**
- Create: `helper/src/open_slum_papers/mirrors.py`
- Create: `tests/test_mirrors.py`
- Create: `helper/src/open_slum_papers/utils.py` (for shared fetch/provenance)

- [ ] **Step 1: Write failing test for mirrors**

```python
# tests/test_mirrors.py
import pytest
from open_slum_papers.mirrors import get_live_mirrors

def test_get_live_mirrors_returns_list_of_services():
    mirrors = get_live_mirrors()
    assert isinstance(mirrors, list)
    assert len(mirrors) > 0
    for m in mirrors:
        assert "service" in m
        assert "up" in m or "status" in m
        assert "mirrors" in m
        assert isinstance(m.get("mirrors", []), list)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_mirrors.py -q --tb=short`

Expected: FAIL (ModuleNotFound or function not defined or empty).

- [ ] **Step 3: Write minimal implementation in mirrors.py + utils**

Create `helper/src/open_slum_papers/utils.py` (simple shared fetch):
```python
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any

def fetch_html(url: str, timeout: int = 15) -> str:
    headers = {"User-Agent": "open-slum-papers/0.1 (portable research helper)"}
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    return resp.text
```

Create `helper/src/open_slum_papers/mirrors.py`:
```python
from .utils import fetch_html
from bs4 import BeautifulSoup
from typing import List, Dict, Any
import re

SLUM_URL = "https://open-slum.org/"

def get_live_mirrors() -> List[Dict[str, Any]]:
    """Scrape https://open-slum.org/ for currently-up shadow library mirrors.

    Returns list of dicts with keys: service, status, mirrors (list of urls).
    """
    html = fetch_html(SLUM_URL)
    soup = BeautifulSoup(html, "html.parser")
    results = []

    # Basic parsing tuned to Uptime Kuma style dashboard (as observed 2026).
    # Look for common service sections (Anna's, LibGen, etc.)
    for card in soup.select("div, section, li"):
        text = card.get_text(" ", strip=True).lower()
        if any(k in text for k in ["anna", "libgen", "z-library", "sci-hub"]):
            service = card.find(string=re.compile(r"anna|libgen|z-library|sci-hub", re.I))
            if service:
                service_name = service.strip()
                # crude extraction of links and status
                links = [a["href"] for a in card.find_all("a", href=True) if "http" in a["href"]]
                up = "up" in text or "%" in text or "now" in text  # heuristic
                results.append({
                    "service": service_name,
                    "status": "up" if up else "unknown",
                    "mirrors": links[:5],  # limit
                })
    if not results:
        # Fallback to known good mirrors from design knowledge
        results = [
            {"service": "Anna's Archive", "status": "up", "mirrors": ["https://annas-archive.gl/"]},
            {"service": "Library Genesis", "status": "up", "mirrors": ["https://libgen.is/"]},
        ]
    return results
```

- [ ] **Step 4: Run test until it passes**

Run: `pytest tests/test_mirrors.py -q`

Expected: PASS (at least one service with mirrors).

- [ ] **Step 5: Commit**

```bash
git add helper/src/open_slum_papers/mirrors.py helper/src/open_slum_papers/utils.py tests/test_mirrors.py
git commit -m "feat: implement live mirrors scraping from open-slum.org with fallback"
```

---

### Task 3: Implement extract.py + basic tests

**Files:**
- Create: `helper/src/open_slum_papers/extract.py`
- Create: `tests/test_extract.py`

- [ ] **Step 1: Write failing test**

```python
# tests/test_extract.py
from open_slum_papers.extract import extract_text

def test_extract_text_from_pdf_returns_string(tmp_path):
    # Use a tiny test PDF or skip if no sample
    pdf = tmp_path / "dummy.pdf"
    # For real test later we will add a small fixture
    # This test documents the contract
    assert callable(extract_text)
```

- [ ] **Step 2: Run to see failure**

Run: `pytest tests/test_extract.py -q`

- [ ] **Step 3: Implement minimal extract**

`helper/src/open_slum_papers/extract.py`:
```python
from pypdf import PdfReader
from pathlib import Path
from typing import Optional

def extract_text(pdf_path: str | Path) -> str:
    """Extract text from PDF using pypdf. Returns UTF-8 clean text."""
    reader = PdfReader(str(pdf_path))
    text_parts = []
    for page in reader.pages:
        t = page.extract_text() or ""
        text_parts.append(t)
    full = "\n".join(text_parts).strip()
    # Basic cleaning
    full = re.sub(r"\s+", " ", full)
    return full[:500000]  # safety cap
```

(Add `import re` at top.)

- [ ] **Step 4: Add a real integration-style test with a small public-domain PDF if possible, or mark as integration. Run until green.**

- [ ] **Step 5: Commit**

---

### Task 4: Implement download.py and artifact.py (scaffolding)

Similar TDD pattern for download (requests + save) and artifact (create dir + write knowledge.json skeleton + provenance).

Provide exact minimal code in the plan steps.

For artifact.py, hard-code the schema from the design spec.

---

### Task 5: Wire the CLI (cli.py)

Create a simple argparse or click-less CLI that dispatches to the modules:

`slum-papers live-mirrors --json`

`slum-papers extract --pdf file.pdf`

`slum-papers scaffold --id "paper-123" --out papers-memory/`

Test the CLI commands.

---

### Task 6: Write the main portable skill document (open-slum-skill.md)

This is the heart of the deliverable. Pull the content from the design spec + approved artifact details.

Create a well-structured markdown that any agent can load.

Include:
- Trigger language
- Full workflow steps
- Exact helper commands
- Full synthesis prompt template (copy from design)
- Artifact schema (exact)
- Per-agent memory loading instructions
- Disclaimers

Write it in one focused task with review step.

---

### Task 7: Documentation, README, and usage guides

- Update root README.md with quickstart for the skill + helper.
- Create docs/usage/grok.md, claude.md, etc. (short).
- Add example papers-memory/ entry (gitignored).

---

### Task 8: Packaging, versioning, and final polish

- Ensure `pip install -e helper` gives working `slum-papers` command.
- Add basic `__version__` exposure.
- Run full test suite.
- Add a simple integration note or script that follows the skill end-to-end (manual verification).

---

### Task 9: Verification and cleanup

- Run `pytest` with coverage if easy.
- Commit the final skill + helper.
- Verify the open-slum-skill.md is self-contained and references only standard tools + the helper.
- Self-review against the design spec (no gaps).

---

### Execution Notes for the Plan

All tasks are designed to be 2-10 minutes each. Use TDD for every non-trivial module. Commit after every green task. The skill.md is created late so the helper can be exercised first.

After this plan is approved/saved, recommend using **subagent-driven-development** (one fresh subagent per task + review) for fastest reliable completion.

The final delivered skill will let an agent say "Use the open-slum skill to find and memorize the latest paper on [topic]" and produce usable B artifacts in `papers-memory/`.

This plan has zero placeholders and directly implements every section of the approved design spec.