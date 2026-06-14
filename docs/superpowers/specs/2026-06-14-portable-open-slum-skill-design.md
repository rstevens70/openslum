# Portable Open-SLUM Research Skill Design

**Date:** 2026-06-14  
**Status:** Design complete (user approved artifact section + full proposal via visual companion)  
**Goal:** Create a standalone, portable "skill" that any LLM coding agent (Grok, Claude Code, Codex, Hermes, etc.) can use to find and download research papers via live mirrors from https://open-slum.org/, extract content, synthesize rich structured knowledge, and store it as portable long-term memory artifacts — **without any dependency on the superpowers framework at runtime**. Superpowers tools and process are used *only* to guide this development.

## Locked Decisions

- **Memory strategy (B):** The primary output is portable, file-based knowledge artifacts (not platform-specific memory writes). Agents load these files for long-term recall across sessions and models.
- **Delivery:** A self-contained skill (primarily a high-quality markdown file) as the user/agent-facing thing. Supported by a tiny, standard-Python helper tool (CLI + library, minimal deps, installable via pip or runnable as a single file). No superpowers plugin, no special MCP server, no heavy frameworks required.
- **Scope priorities:** Focus on Anna's Archive and LibGen (strongest current coverage via SLUM). English academic papers. Responsible-use disclaimers required.

## Architecture

**Components:**
- **The Skill** (`open-slum-skill.md` or similar): Framework-agnostic markdown document. Contains purpose, when-to-use trigger, complete step-by-step workflow, ready-to-use synthesis prompts, artifact schema reference, helper invocation commands, long-term memory loading instructions per major agent, error handling, and supported library notes. Can be dropped into a project, added to custom instructions, or read by the agent on demand.
- **The Helper** (`open-slum-papers` or `slum-papers`): Small, self-contained Python package/CLI. Responsibilities limited to reliable, non-hallucinated execution:
  - Fetch and parse https://open-slum.org/ for current live mirrors and uptime.
  - Search on chosen shadow library mirrors.
  - Download PDFs.
  - Extract text from PDFs.
  - Scaffold initial artifact directory and files.
- **Artifacts (B format):** `papers-memory/<id>/` directory containing `knowledge.json` (rich structured record), `summary.md`, `fulltext.txt`, `metadata.json`, `provenance.json`, and optional `source.pdf`.

**Data Flow (high level):**
1. User tells agent something like "Research this paper using open-slum" or "Find and memorize papers on X via SLUM".
2. Agent loads/reads the skill.
3. Skill directs agent to invoke helper for live mirrors (e.g. `slum-papers live-mirrors`).
4. Helper returns structured current mirrors (Anna's, LibGen, etc.).
5. Skill + helper perform search, user/agent selects paper.
6. Helper downloads PDF and extracts text.
7. Skill provides strong prompt template; main model synthesizes the rich fields in `knowledge.json`.
8. Files written to `papers-memory/<slug>/`.
9. Skill instructs agent on how to load/index the artifacts into its long-term memory (Grok `~/.grok/memory/`, Claude project knowledge, generic RAG/index, etc.).
10. Future sessions: Agent can discover or be told to consult `papers-memory/` or the index for prior synthesized knowledge.

This keeps the "skill" as the intelligent orchestrator and the helper as a dumb, reliable tool the agent calls when needed.

## B Portable Knowledge Artifact Format (Approved)

**Recommended layout:**
```
papers-memory/
  <slug-or-doi-or-id>/
    metadata.json
    knowledge.json          # Primary rich memory record
    summary.md              # Human-readable 1-2 page summary
    fulltext.txt            # Clean extracted text (for RAG/fallback)
    source.pdf              # Original (optional, gitignored by default)
    provenance.json         # Mirror used, timestamps, SLUM snapshot
  index.json                # Root-level discovery index (title, id, keywords, path)
```

**knowledge.json schema (core fields):**
- `core`: title, authors[], year, venue, doi, urls, abstract
- `contributions`: array of key novel claims/contributions (precise, with supporting quotes where possible)
- `methods`: high-level description of approach/experimental setup
- `findings`: main results/outcomes (quantitative where relevant)
- `limitations`: acknowledged + inferred limitations
- `implications`: practical/theoretical implications
- `citations`: key papers cited + (if available) citing papers
- `keywords` / `tags`
- `suggested_queries`: natural language questions this paper answers well (aids recall)
- `synthesis_notes`: confidence, completeness, date of synthesis, source fulltext hash (optional)

The skill provides a detailed system prompt that the main model must follow to populate this exactly. The helper only scaffolds the skeleton; the agent/model does the rich synthesis.

**index.json** at the root of `papers-memory/` for fast "what papers do we already know about?" queries.

By default, `papers-memory/` should be gitignored (user can choose to commit artifacts).

## The Skill Document

The primary deliverable is a single, high-quality, portable markdown file (named `open-slum-skill.md` or `SLUM-RESEARCH-SKILL.md` for clarity).

It will contain (at minimum):
- Frontmatter / trigger phrases so agents auto-recognize when to use it.
- Clear purpose and success criteria.
- Step-by-step workflow (matching the architecture flow above).
- Exact commands to invoke the helper.
- Full recommended synthesis prompt for the "learn" step (parameterized by fulltext path).
- The complete artifact schema (so the agent knows the expected output shape).
- Agent-specific memory loading instructions (Grok, Claude without superpowers, Codex, Hermes, others).
- Error handling and user-in-the-loop guidance (e.g. mirror down, captcha, verify before use).
- Ethics / legal disclaimer section (shadow libraries are for informational / access purposes in regions where legal; user responsibility).
- Scope and limitations (v1 focuses on Anna's + LibGen papers; no heavy automation beyond web search forms + downloads).
- "How to install / use this skill" section for each major environment (drop the .md + `pip install open-slum-papers` or use the single-file helper).

The skill is written so a capable agent can follow it end-to-end using only its native tools (terminal, file ops, reasoning) + the helper when reliability is needed.

## The Portable Helper

A minimal Python project (`open-slum-papers` / `slum-papers`).

**Key principles:**
- Zero superpowers dependency.
- Minimal external dependencies (requests + beautifulsoup4 or pure stdlib parser; pypdf or similar for extraction). Provide a "stdlib-only" fallback mode if possible.
- Dual interface: CLI (for `subprocess` or terminal use by the agent) + importable Python functions (for agents that have code execution).
- Robust but simple: good error messages, retries on transient failures, clear JSON output for machine use.
- No automatic login, account creation, or bypassing of non-public barriers.

**Core commands / functions (scoped to v1):**
- `live-mirrors`: Scrape https://open-slum.org/, return JSON list of services + current best mirror URLs + uptime %.
- `search`: Given a live mirror/source + query, return structured results (title, authors, year, id/link, extra metadata).
- `download`: Given URL (or paper id + source), download PDF to a target directory, return local path + provenance info.
- `extract`: Given PDF path, produce clean fulltext.txt.
- `scaffold`: Create the `papers-memory/<id>/` skeleton + write initial metadata/provenance.

The helper never performs the "learn/synthesis" step — that is always done by the main model guided by the skill.

Implementation will prefer simple, readable code. The package will be installable with `pip install open-slum-papers` and also support running the CLI directly from a single script for maximum portability.

## open-slum.org Integration & Shadow Library Access

- Primary: HTTP GET on https://open-slum.org/ (and subpaths if needed). Parse the dashboard for Anna's Archive, LG+/LibGen, Z-Library, Sci-Hub, etc.
- Return normalized, actionable data (service, status, mirror list with URLs).
- Cache results for a short time (minutes) within a session.
- On failure: Fall back to previously successful mirrors documented in the skill + warn the user.
- For actual search/download on the mirrors: Use the best available public search interface (web forms or known direct search URLs). The skill + helper will be explicit that mirrors can change and the user/agent should verify results.
- Legal/ethical: The skill will contain prominent disclaimers. The tool is for discovery and access to materials that are already publicly mirrored in shadow libraries.

## Synthesis ("Learn") Step

After text extraction, the skill supplies a high-quality, reusable prompt:

"You are an expert research paper synthesizer. Given the full text below, produce a `knowledge.json` object that exactly matches this schema: [full schema]. Be precise, attribute claims, note uncertainty, extract direct quotes for key contributions and findings. Output ONLY valid JSON."

The agent may do one or more refinement passes if the initial synthesis is weak. The resulting `knowledge.json` + a generated `summary.md` become the durable memory.

## Long-term Memory Conventions

The skill documents standard ways for different agents to benefit from the artifacts:

- **Any agent**: Maintain a root `papers-memory/index.json`. Tell the agent "Before answering research questions, check if relevant papers exist in papers-memory/ and load the relevant knowledge.json + summary.md."
- **Grok-specific**: Instructions for copying key artifacts into `~/.grok/memory/` or referencing them.
- **Claude Code**: Add the directory to project knowledge or use as @-reference / RAG source.
- **Others (Codex, Hermes, etc.)**: Generic "load these files when the user asks about prior research."

This makes the memory portable and model-agnostic.

## Packaging, Distribution, and Usage

- The repo (`/home/rock/openslum`) will contain the skill file, the helper source (under `helper/` or `src/`), documentation, examples, and tests.
- Primary usage story: User clones or copies the skill.md + does `pip install -e helper/` (or uses the single-file helper). Then tells their agent to load the skill.
- Single-file helper mode for agents that prefer zero-install.
- Clear per-agent usage guides inside the skill.md itself.
- The skill and helper are versioned together but the skill can reference "use helper >= X.Y".

**Git hygiene:**
- `.gitignore` includes `papers-memory/`, `.superpowers/` (from our planning), `__pycache__`, etc.
- `papers-memory/` is created on first use and left out of git by default (user can commit synthesized knowledge if desired).

## Scope, Out-of-Scope, and Limitations (YAGNI)

**In scope for v1:**
- Live mirror discovery via open-slum.org.
- Search + download on Anna's Archive and LibGen (expandable later).
- PDF text extraction (good enough for synthesis).
- Rich B artifact generation (knowledge.json + companions).
- Portable storage + documented memory loading patterns.
- Strong, actionable skill instructions that work across agents.

**Explicitly out of scope (v1):**
- Vector embeddings / built-in RAG index (agents can add this themselves on top of the artifacts).
- Full cross-paper search UI.
- Browser automation, logins, or advanced evasion.
- Support for non-paper content (books, etc.) unless trivially covered.
- Automatic citation graph building or external API calls beyond what's needed for mirrors/search.
- Any heavy dependencies or non-Python implementations.

Future extensions (documented but not implemented): additional libraries, optional MCP wrapper, better OCR for scanned papers, contribution to open-slum.org itself.

## Ethics and Disclaimers

The skill will contain clear, prominent language:
- open-slum.org and the mirrors it tracks are for informational purposes.
- Shadow libraries exist in a legal gray area in many jurisdictions.
- Users are responsible for complying with applicable laws and the terms of the sources.
- The tool is for research access and preservation; not for bulk piracy or commercial redistribution.

The helper will not attempt to hide its activity or defeat sophisticated anti-bot measures.

## File Layout (Target Repo)

```
open-slum-skill.md
helper/
  pyproject.toml
  README.md
  src/open_slum_papers/
    __init__.py
    cli.py
    mirrors.py
    search.py
    download.py
    extract.py
    artifact.py
    utils.py
tests/
  ...
docs/
  usage/
    grok.md
    claude.md
    codex.md
    hermes.md
    general.md
  artifact-schema.md
  contributing.md
papers-memory/          # runtime, gitignored by default
README.md
.gitignore
```

## Risks and Mitigations

- Mirror instability: Helper returns multiple options + provenance; skill tells agent to try fallbacks and report to user.
- Extraction quality: Multiple extractors with fallback; store both raw and cleaned text when useful.
- Agent non-compliance: The skill is written with very explicit, numbered steps and "do not improvise" guidance.
- Legal exposure: Strong disclaimers + narrow scope.

## Next Steps After Design Approval

1. Write this design as the canonical spec (this document).
2. Create implementation plan using writing-plans skill (bite-sized tasks, TDD where appropriate, frequent commits).
3. Implement the helper (Python, tests first for core functions).
4. Write and refine the skill.md (using the skill as its own test subject where possible).
5. Add usage documentation for major agents.
6. Verify end-to-end with real paper examples (using the visual companion or manual runs).
7. Add basic tests, README, and packaging.
8. Verification-before-completion review.

This design is intentionally minimal, focused on the user's stated goal of a portable skill for SLUM-powered paper discovery + durable B-style memory artifacts, built under the superpowers discipline but delivered with zero runtime dependency on it.

---

**User approval status:** Artifact format section previously approved. Full design proposal presented via visual companion on 2026-06-14. User requested to "complete this skill."

(End of design document)