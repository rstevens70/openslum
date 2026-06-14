---
title: "open-slum-skill"
description: "Portable, framework-agnostic skill for any LLM coding agent to discover live mirrors via open-slum.org, download research papers from shadow libraries (Anna's Archive / LibGen focus), extract text, synthesize rich structured B-style knowledge artifacts, and persist them portably for long-term cross-session / cross-model memory use."
version: "0.1.0"
pairs_with: "open-slum-papers 0.1.0 (slum-papers CLI)"
---

# Open-SLUM Portable Research Skill

**Primary deliverable:** This single self-contained Markdown file.  
Any capable LLM coding agent (Grok, Claude, Codex, Hermes, Cursor, plain terminal agents, etc.) can load it by reading the file, including its path in project instructions / custom instructions, or having it in context. No special framework, MCP server, or runtime superpowers required at use time.

The skill orchestrates the workflow intelligently. It directs you to use the tiny, reliable `slum-papers` helper **only** for mechanical, non-hallucinated actions (mirror discovery, downloads, extraction, initial scaffolding). **You (the main model) always perform synthesis, reasoning, field population, summary writing, and memory indexing.**

## Purpose

Enable reliable, durable, portable capture and long-term recall of academic paper knowledge using live shadow-library mirrors tracked by https://open-slum.org/.

- Discover current live mirrors.
- Download PDFs from primary sources (starting with Anna's Archive and Library Genesis / LibGen).
- Extract clean full text.
- Synthesize rich, queryable, attributable structured knowledge (B format).
- Store everything as ordinary files that survive model switches, context resets, and sessions.
- Make the knowledge loadable as long-term memory with minimal friction for many agents.

Success = a complete, accurate `papers-memory/<id>/` artifact that a future invocation of any supported agent can discover via `index.json` and load the `knowledge.json` + `summary.md` (plus fulltext for RAG fallback) without re-researching.

## When to Use / Trigger Language

Load and follow this skill (read the entire document into active context or instructions) on any of these user requests or close variants:

- "Use the open-slum skill to research [topic / title / DOI / author]."
- "Find and memorize this paper using open-slum / SLUM."
- "Download and synthesize [paper] via slum-papers / open-slum.org mirrors."
- "Research the latest work on X and add it to papers-memory using the portable open-slum skill."
- "Load the open-slum research skill and process these papers."
- "Use open-slum to find, extract, learn, and store this paper as durable memory."
- Any explicit "follow open-slum-skill.md" or "consult the SLUM skill for paper workflows."

If the user mentions "shadow libraries", "Anna's Archive", "LibGen", "open-slum.org", or "portable paper memory artifacts", strongly consider loading this skill.

**Do not improvise.** If the request is ambiguous, ask the user for a specific title/DOI/URL and confirm before downloading or synthesizing. Always surface the ethics/legal section to the user on first use in a session.

## Scope and Limitations (v1 – YAGNI)

**In scope:**
- Live mirror discovery via scraping https://open-slum.org/ (with hardcoded fallback).
- Anna's Archive and Library Genesis (LibGen) as primary targets (strongest current coverage).
- Direct PDF download given a URL, PDF text extraction (pypdf-based), and B-artifact scaffolding.
- High-quality synthesis of the approved `knowledge.json` schema from full text (you do this).
- Portable file-based storage under `papers-memory/`.
- Documented per-agent memory loading patterns.
- Strong, actionable instructions that work for agents using only native tools + the helper CLI.

**Explicitly out of scope (do not implement or promise in v1):**
- Any built-in vector embeddings, RAG index, or semantic search over papers-memory (agents may layer this on top of the artifacts if desired).
- A `slum-papers search` subcommand or automatic form-filling on mirrors (current helper provides only direct-URL download; you obtain the exact PDF URL via the mirror sites listed by live-mirrors or user guidance).
- Browser automation, login, CAPTCHA solving, account creation, or sophisticated evasion.
- Non-paper content (books, magazines, datasets) unless trivially covered by the same PDF flow.
- Automatic citation graph construction or external API calls beyond open-slum.org scraping.
- Heavy dependencies or non-Python implementations.
- Bulk / mass downloading.

Mirrors change frequently. The helper returns multiple options + provenance. Always verify URLs with the user before download. Extraction quality varies for scanned or image-heavy PDFs (pypdf text extraction; no OCR in v1).

Future extensions (not built): additional libraries, optional MCP wrapper, better OCR, contribution back to open-slum.org, index.json auto-maintenance helpers.

## Ethics and Legal Disclaimers

**Read and acknowledge before any action.**

- https://open-slum.org/ and the mirrors it tracks (Anna's Archive, LibGen, etc.) are provided for **informational and preservation purposes**.
- Shadow libraries operate in a legal gray area in many jurisdictions. Materials may be copyrighted in your location.
- **You and the end user are solely responsible** for complying with all applicable laws, institutional policies, and the terms of service of any site or mirror.
- This skill + helper is intended for legitimate research access, scholarship, and personal preservation. It is **not** for bulk piracy, commercial redistribution, or circumventing paywalls in bad faith.
- The helper makes no attempt to hide its traffic, defeat advanced anti-bot measures, or create accounts. It uses a plain User-Agent identifying itself as "open-slum-papers".
- If a mirror requires solving a CAPTCHA or human interaction, stop and ask the user to complete it (or choose a different mirror).
- Always give the user the final say before writing durable memory artifacts or downloading large files.
- If in doubt about legality or appropriateness for the user's context, refuse or require explicit confirmation.

Prominently remind the user of these points the first time the skill is invoked in a conversation.

## Prerequisites and Installation / "How to Use This Skill"

The skill is the Markdown (this file). The companion helper is a tiny, pure-Python package with zero superpowers / special-framework dependencies at runtime.

### Standard installation (recommended)
1. Have the repo (or at minimum this `open-slum-skill.md` + the `helper/` directory) available in your working environment.
2. From the repository root:
   ```bash
   pip install -e helper/
   ```
   (Or `cd helper && pip install -e .`)
3. Verify:
   ```bash
   slum-papers --help
   ```
4. You can now invoke the commands below. The console script `slum-papers` is the stable interface.

Alternative no-install / single-file-friendly invocation (after ensuring the package is on the Python path):
```bash
PYTHONPATH=helper/src python3 -m open_slum_papers.cli --help
# or the same for any subcommand
```

The helper also exposes importable functions (`from open_slum_papers.mirrors import get_live_mirrors`, etc.) for agents that have direct code execution.

**Per-environment quickstarts (add this file + the above install steps to your instructions):**

- **Grok (any interface) / terminal agents**: Add the path to `open-slum-skill.md` to your project or persistent instructions. Or paste key sections. After `pip install -e helper/`, tell the agent "load the open-slum skill" or use trigger phrases.
- **Claude (project / custom instructions / Artifacts)**: Drop `open-slum-skill.md` into the project. Use the "Add to project knowledge" / @-reference feature on the `papers-memory/` directory (and the skill file itself). Reference the skill explicitly in custom instructions.
- **Cursor, Windsurf, Continue.dev, VS Code agents, etc.**: Place `open-slum-skill.md` at repo root or in `.cursor/rules/`, `.windsurf/`, or equivalent. Include "Always consult open-slum-skill.md for any paper research / SLUM / shadow library task" in rules. Install the helper as above.
- **Plain Codex / Hermes / other LLM coding agents**: Read the full skill file at the start of any relevant session (or keep a short "load open-slum-skill.md" bootstrap in system prompt). Use terminal tool to run the `slum-papers` commands.
- **Cross-model portability**: The artifacts under `papers-memory/` are plain JSON + Markdown + TXT + optional PDF. Any future agent just needs the instruction "Before answering research questions, check papers-memory/index.json and load the matching knowledge.json + summary.md + relevant excerpts from fulltext.txt."

Git hygiene note: `papers-memory/` (and its contents) is already listed in `.gitignore` at repo root. Synthesized knowledge can be committed if the user chooses, but is excluded by default.

## Exact Helper Commands (slum-papers)

All examples assume the helper is installed (`slum-papers` in PATH) or invoked via the `python3 -m` form. Commands are intentionally minimal. They return structured data (pretty text or `--json`) and never perform synthesis.

**Top level:**
```bash
slum-papers --help
# usage: slum-papers [-h] {live-mirrors,extract,download,scaffold} ...
```

**1. live-mirrors** – Discover currently live shadow library mirrors (scrapes open-slum.org with fallback).
```bash
slum-papers live-mirrors
slum-papers live-mirrors --json
```
- `--json`: Emit machine-readable JSON (preferred when you will parse the result programmatically).
- Sample (fallback or live; structure is stable):
  ```json
  [
    {
      "service": "Anna's Archive",
      "status": "up",
      "mirrors": ["https://annas-archive.gl/"]
    },
    {
      "service": "Library Genesis",
      "status": "up",
      "mirrors": ["https://libgen.is/"]
    }
  ]
  ```
- Always prefer the JSON form in agent workflows. Present the base mirror URLs to the user for confirmation.

**2. extract** – Extract text from a local PDF (uses pypdf + basic cleanup; capped for safety).
```bash
slum-papers extract --pdf path/to/paper.pdf
slum-papers extract --pdf path/to/paper.pdf --out papers-memory/my-paper/fulltext.txt
```
- Writes to stdout by default (or `--out` file).
- On success with `--out`, a confirmation is written to stderr.
- Use this after download (or on any PDF the user supplies).

**3. download** – Stream a PDF from a **direct URL** into a directory (returns provenance JSON).
```bash
slum-papers download --url "https://example-mirror.org/download/12345.pdf" --out papers-memory/my-paper --filename source.pdf
```
- `--url`: Must be a direct PDF link (not a search or landing page).
- `--out`: Target directory (created if needed).
- `--filename`: Defaults to `source.pdf`.
- Output: JSON with `url`, `local_path`, `timestamp`, `size`.
- This is the **only** reliable way to get the bytes via the helper. You must first obtain the exact direct URL (via live mirrors + user / your knowledge of the mirror's download links).

**4. scaffold** – Create the skeleton B-artifact directory and files for a paper (hard-codes the approved schema).
```bash
slum-papers scaffold --id "10.1234/example.2026" --out papers-memory
slum-papers scaffold --id "my-custom-slug" --out papers-memory --metadata '{"title": "My Paper", "authors": ["A. B. Author"], "year": 2026}'
```
- `--id` (required): Used as the subdirectory name under `--out` (use a stable slug, DOI, or short identifier; avoid spaces).
- `--out`: Defaults to `papers-memory`.
- `--metadata`: Optional JSON string written verbatim to `metadata.json` (useful to seed title/authors/year early).
- Output: JSON with `base_dir` and `files` list.
- Created files (always):
  - `metadata.json`
  - `knowledge.json` (populated with the full B_SCHEMA skeleton – see below)
  - `summary.md` (minimal placeholder)
  - `fulltext.txt` (empty – you will overwrite after extract)
  - `provenance.json` (initial record)

**Do not call non-existent commands.** There is no `search` subcommand in v1. Obtain direct download URLs via the mirror homepages returned by `live-mirrors` (user typically supplies or confirms the final PDF link after a manual or conceptual search on the mirror).

Error behavior (all commands): On failure, prints `Error: ...` to stderr and exits non-zero. You must handle this (surface to user, try fallback mirror, etc.).

## Full End-to-End Workflow (Numbered – Follow Exactly)

1. **Load this skill.** Confirm the user's request matches a trigger. Read the full ethics section aloud / surface it and obtain confirmation if this is the first use in the session.

2. **Discover live mirrors.**
   ```bash
   slum-papers live-mirrors --json
   ```
   Parse the result. Present the service names + mirror base URLs to the user. Ask which service/mirror to use (default to Anna's Archive or LibGen if available and "up").

3. **Identify the specific paper and obtain a direct PDF download URL.**
   - Ask the user for title, authors, year, DOI, or a link.
   - Using a live mirror base URL, either:
     - Instruct the user to visit the mirror and locate the paper (they will provide you the direct PDF URL), **or**
     - If you have reliable prior knowledge of the mirror's URL patterns and the user confirms, construct a candidate direct URL.
   - **Never guess or fabricate a download link.** Require explicit user confirmation of the exact `--url` value before calling download.
   - Record the chosen mirror in your notes for provenance.

4. **Scaffold the artifact skeleton (do this early, before or immediately after download).**
   Choose a stable `--id` (e.g. DOI with slashes turned to dashes, or a clean slug).
   ```bash
   slum-papers scaffold --id "10.5555/example-paper-2026" --out papers-memory --metadata '{"title": "...", "authors": [...], "year": 2026, "doi": "10.5555/..."}'
   ```
   Note the returned `base_dir` (e.g. `papers-memory/10.5555-example-paper-2026`).

5. **Download the PDF (optional but recommended for `source.pdf`).**
   ```bash
   slum-papers download --url "<CONFIRMED_DIRECT_PDF_URL>" --out "<base_dir>" --filename source.pdf
   ```
   Capture the returned provenance JSON. Later merge useful fields into `provenance.json`.

6. **Extract the full text.**
   ```bash
   slum-papers extract --pdf "<base_dir>/source.pdf" --out "<base_dir>/fulltext.txt"
   ```
   (Or run without `--out` and capture stdout, then write it yourself.)
   Verify that `fulltext.txt` now contains substantial content. If extraction is poor (very short or garbage), note it in synthesis_notes and consider falling back or asking the user for a better source.

7. **Synthesize the rich knowledge (you, the main model, do this – never delegate to helper).**
   Read the entire contents of `<base_dir>/fulltext.txt`.
   Invoke the exact **Synthesis Prompt Template** below (copy the full prompt, substitute the fulltext, and the current B schema if you have an updated version).
   - Perform the synthesis.
   - Output must be valid JSON matching the schema exactly.
   - If the first pass is incomplete or low-confidence, do 1–2 refinement passes (ask for more detail on specific fields while staying in the same schema).
   - After you have the completed `knowledge.json` object, **overwrite** `<base_dir>/knowledge.json` with the pretty-printed JSON.
   - Simultaneously author a high-quality, self-contained `summary.md` (1–2 pages, human-readable, citing key claims from the synthesized knowledge). Overwrite the placeholder.
   - Update `provenance.json` with the download timestamp, mirror(s) used, any `source.pdf` size, and the live-mirrors snapshot (if captured).
   - Optionally copy or keep `source.pdf` (it is large; many users will `.gitignore` it individually or rely on the top-level ignore).

8. **Update / create the discovery index.**
   Ensure `papers-memory/index.json` exists at the `papers-memory/` root (sibling to the individual paper directories).
   Append or upsert an entry for this paper:
   ```json
   {
     "id": "10.5555-example-paper-2026",
     "title": "...",
     "authors": [...],
     "year": 2026,
     "keywords": [...],
     "path": "papers-memory/10.5555-example-paper-2026",
     "added": "2026-06-14T..."
   }
   ```
   Re-write the whole index as a JSON array (or object with a `papers` key). This enables fast "do we already know about X?" checks in future sessions.

9. **Persist and surface.**
   Tell the user the artifact location and a short summary of what was captured.
   Offer to load the new `knowledge.json` + `summary.md` into the current context for immediate follow-up questions.
   Record in your own session notes: "Paper X is now in long-term memory at papers-memory/<id>."

10. **Future use (any agent).** On any research-related query:
    - Check whether `papers-memory/index.json` exists.
    - Load it.
    - For relevant entries, read the corresponding `knowledge.json`, `summary.md`, and excerpts from `fulltext.txt`.
    - Cite the synthesized knowledge and note the source artifact path.
    - Only re-run the workflow for truly new material.

**User-in-the-loop checkpoints (mandatory):** After step 2 (mirrors), after identifying the PDF URL (step 3), and before final write of synthesized knowledge (after step 7). Never silently commit a paper to memory.

## Synthesis Prompt Template ("Learn" Step)

Copy and use this prompt verbatim (or with only the fulltext and schema substituted). It is the reusable heart of rich artifact creation. The helper never runs synthesis.

```
You are an expert research paper synthesizer and knowledge archivist.

You have been given the full extracted text of an academic paper (below). Your sole task is to produce a single, complete, high-fidelity `knowledge.json` object that strictly follows the exact schema provided.

SCHEMA (exact – every top-level key and every sub-key must be present; use the types shown; never add extra top-level keys):

{
  "core": {
    "title": "string",
    "authors": ["string", ...],
    "year": number or null,
    "venue": "string",
    "doi": "string",
    "urls": ["string", ...],
    "abstract": "string"
  },
  "contributions": [ "string (precise claim or novel contribution, ideally with a short supporting quote or page reference)", ... ],
  "methods": "string (high-level description of the approach, experimental setup, data, models, etc.)",
  "findings": "string (main results and outcomes; include quantitative values, effect sizes, or key qualitative conclusions where present)",
  "limitations": "string (explicitly acknowledged limitations in the paper + any additional limitations you can reasonably infer from the text or methodology)",
  "implications": "string (practical, theoretical, or societal implications discussed or clearly implied)",
  "citations": [ "string (key cited works in the paper; include full citation if given, or title+authors+year; optionally note highly relevant citing works if inferable)", ... ],
  "keywords": ["string", ...],
  "suggested_queries": ["string (natural-language questions that this paper answers well and that a future user might ask)", ...],
  "synthesis_notes": {
    "confidence": "high | medium | low (your overall confidence in the completeness and accuracy of this synthesis)",
    "completeness": "string (brief note on any sections of the paper that were weak, missing, or hard to parse)",
    "date": "YYYY-MM-DD or ISO timestamp of this synthesis",
    "source_fulltext_hash": "string (short hash or first 16 chars of a strong hash of the fulltext you were given, if easily computed; otherwise a note)"
  }
}

INSTRUCTIONS (follow strictly – do not improvise):
- Be precise and attributable. For contributions and findings, include direct short quotes from the text where possible and note location (e.g. "p. 7: '...quote...'").
- Do not hallucinate numbers, authors, results, or claims. If something is not clearly stated, use conservative language or leave the field minimal but present.
- Use the paper's own terminology and nomenclature.
- Fill every field. Empty arrays [] or "" strings are acceptable when genuinely absent, but prefer to extract something useful.
- After the JSON, you may be asked for a separate human-readable summary.md – do not include it here.
- Output ONLY valid JSON. No markdown fences, no explanatory prose before or after the JSON object, no trailing commas, no comments. The very first character of your response for this step must be '{'.

FULL TEXT TO SYNTHESIZE:

<FULLTEXT_GOES_HERE – paste the entire contents of the paper's fulltext.txt>

End of prompt. Now produce the knowledge.json.
```

**Usage in workflow (step 7):** After extraction, read `fulltext.txt`, insert its full content into the prompt in place of `<FULLTEXT_GOES_HERE>`, send the prompt (you may do this in one shot or across a few refinement messages while staying on the same paper). Take the resulting JSON, pretty-print it, and write it to disk. Then write the companion `summary.md`.

You may run a second synthesis pass focused on weak fields if `synthesis_notes.confidence` is not "high".

## B Portable Knowledge Artifact Format (Exact – Approved Design + Implementation)

**Recommended directory layout** (created incrementally by you + the helper):

```
papers-memory/
  index.json                     # Root discovery index (maintained by agent)
  <slug-or-doi-or-id>/           # e.g. 10.1234-example-2026 or my-paper-slug
    metadata.json                # Lightweight record (id, title seed, created date, etc.)
    knowledge.json               # PRIMARY rich memory record – the B artifact
    summary.md                   # Human-readable 1–2 page executive summary
    fulltext.txt                 # Clean extracted text (for future RAG, verification, or re-synthesis)
    source.pdf                   # Original PDF (optional; large; often gitignored)
    provenance.json              # Mirror(s) used, timestamps, download details, SLUM snapshot
```

**What `slum-papers scaffold` actually creates (v1 implementation):**
- The `<id>/` subdirectory under the chosen `--out`.
- The five files: `metadata.json`, `knowledge.json` (pre-populated with the skeleton below), `summary.md`, `fulltext.txt`, `provenance.json`.
- It does **not** create `index.json` (you maintain it) or place `source.pdf` (use `download` + desired filename, or copy the PDF in yourself).

**knowledge.json schema (exact – this is the hard-coded B_SCHEMA used by the helper and that your synthesis must obey):**

```json
{
  "core": {
    "title": "",
    "authors": [],
    "year": null,
    "venue": "",
    "doi": "",
    "urls": [],
    "abstract": ""
  },
  "contributions": [],
  "methods": "",
  "findings": "",
  "limitations": "",
  "implications": "",
  "citations": [],
  "keywords": [],
  "suggested_queries": [],
  "synthesis_notes": {
    "confidence": "",
    "completeness": "",
    "date": "",
    "source_fulltext_hash": ""
  }
}
```

Field guidance (for the synthesis prompt and your reasoning):
- `core.*`: Standard bibliographic metadata. Pull from the paper header, PDF metadata, or explicit statements. `urls` can include the mirror download link + DOI resolver if known.
- `contributions`: Array of the paper's key novel claims. Be specific and quote-supported.
- `methods`: High-level only (no need to reproduce every hyper-parameter).
- `findings`: The actual results the authors highlight.
- `limitations` + `implications`: Both explicit and reasonably inferred.
- `citations`: Focus on the most important ones referenced in the text.
- `keywords` / `tags`: Author keywords + any additional high-value ones you derive.
- `suggested_queries`: 5–12 natural language questions a future user might ask that this paper is the best answer for.
- `synthesis_notes`: Self-assessment + traceability. Date the synthesis. The hash helps detect if the underlying fulltext changed.

**Other files (your responsibility to populate/keep accurate):**
- `metadata.json`: Can be a superset of core bibliographic info + timestamps. The scaffold seeds it from the `--metadata` arg or a minimal object.
- `provenance.json`: Must record which mirror(s) were used, the `live-mirrors` snapshot if available, download time, and the local `source.pdf` path if present.
- `fulltext.txt`: Exact output of the extract step (or your cleaned version). Never synthesize without a real fulltext source.
- `summary.md`: Standalone, readable artifact. Start with title/authors/year, then key contributions, methods overview, main findings, and implications. Use the synthesized knowledge.json as source of truth.
- `source.pdf`: The original bytes. Optional for the artifact but extremely valuable for verification.

**index.json (root) example shape (maintain as a JSON array or `{ "papers": [...] }`):**
```json
[
  {
    "id": "10.5555-example-paper-2026",
    "title": "Example Paper Title",
    "authors": ["Author One", "Author Two"],
    "year": 2026,
    "keywords": ["topic-a", "method-b"],
    "path": "papers-memory/10.5555-example-paper-2026",
    "added": "2026-06-14T12:00:00Z"
  }
]
```

## Long-term Memory Usage Conventions

The entire point of B artifacts is portability.

**Universal rule (tell every agent):**  
"Before answering any question that might benefit from prior research, first check whether `papers-memory/index.json` exists. If it does, load it, identify relevant paper directories, read their `knowledge.json` and `summary.md` (and `fulltext.txt` excerpts as needed), and use that synthesized knowledge. Cite the artifact path."

**Grok-specific:**
- Copy high-value `knowledge.json` + `summary.md` (and optionally the index) into `~/.grok/memory/` (or a `papers/` subfolder) so they become part of persistent memory across chats.
- Or add a persistent instruction: "For academic topics, always consult the open-slum papers-memory/ directory in the current workspace (or the copied version in ~/.grok/memory/)."

**Claude (and similar project-oriented agents):**
- Add the entire `papers-memory/` folder to Project Knowledge.
- Use @-mentions: "@papers-memory/10.5555-.../knowledge.json summarize the contributions for me".
- Include a short rule: "When the user asks research questions, load relevant entries from papers-memory/ using the index."

**Codex, Hermes, Continue, Aider, and other terminal / file-based agents:**
- The instruction above ("check papers-memory/index.json...") is sufficient.
- Some support "rules" or "memory" files – symlink or copy key artifacts there.

**Any agent:** The artifacts are ordinary files. You can `cat`, `grep`, or feed excerpts into context. No special loader required. This is the source of the "portable" property.

## Error Handling and Practical Guidance

- Mirror returns no results or all "unknown": Fall back to the design's known-good mirrors, surface the list to the user, and let them pick or supply a URL.
- Download fails (404, timeout, captcha page instead of PDF): Report the exact error, suggest the next mirror from the live list, or ask the user for an alternative direct link.
- Extract produces almost no text: Note in `synthesis_notes.completeness`. Consider asking the user to supply a text version or OCRed file. Never fabricate content.
- Synthesis yields weak or hallucinated-looking fields: Re-run the prompt with a narrower focus ("re-extract only the contributions section with verbatim quotes") or ask the user to provide key quotes from the paper.
- User changes their mind: The files are just files – they can be deleted or edited by hand. Update the index accordingly.

Always prefer explicit user confirmation over silent progress on downloads or memory writes.

## Versioning and Updates

This skill document (v0.1.0) is paired with the `open-slum-papers` helper at version 0.1.0 (the `slum-papers` CLI and library functions).

When either changes in a way that affects the workflow, commands, schema, or prompts, both should be updated together and the version numbers kept in sync inside this frontmatter.

The skill is intentionally minimal and stable. Do not extend it with new commands or features beyond what is described here.

---

**End of open-slum-skill.md**

This document is the complete, primary, portable skill. It was synthesized directly from the approved design spec (2026-06-14-portable-open-slum-skill-design.md) and the exact state of the helper after Tasks 1–5 (verified CLI surface, B_SCHEMA, scaffold layout, command flags, and behavior). Any agent that can read a file and run terminal commands (or has the helper installed) can follow it end-to-end.
