from pathlib import Path
from typing import Dict, Any
import json
import time

B_SCHEMA = {
    "core": {
        "title": "",
        "authors": [],
        "year": None,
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

def scaffold_artifact(paper_id: str, base_dir: str | Path = "papers-memory", metadata: Dict[str, Any] = None) -> Dict[str, Any]:
    """Create papers-memory/<paper_id>/ with skeleton files per design B format.
    Returns dict with paths created.
    """
    base = Path(base_dir) / paper_id
    base.mkdir(parents=True, exist_ok=True)

    # metadata.json (minimal)
    meta = metadata or {"id": paper_id, "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (base / "metadata.json").write_text(json.dumps(meta, indent=2))

    # knowledge.json skeleton (hard-code full B schema)
    (base / "knowledge.json").write_text(json.dumps(B_SCHEMA, indent=2))

    # summary.md skeleton
    (base / "summary.md").write_text("# Summary\n\n(Agent fills this after synthesis.)\n")

    # fulltext.txt skeleton (placeholder)
    (base / "fulltext.txt").write_text("")

    # provenance.json skeleton
    prov = {
        "paper_id": paper_id,
        "source": "unknown",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "mirrors_used": []
    }
    (base / "provenance.json").write_text(json.dumps(prov, indent=2))

    return {
        "base_dir": str(base),
        "files": [str(p) for p in base.iterdir()]
    }
