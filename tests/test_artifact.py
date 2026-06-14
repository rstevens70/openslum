# tests/test_artifact.py
import json
from pathlib import Path

import pytest

from open_slum_papers.artifact import scaffold_artifact, B_SCHEMA


def test_scaffold_artifact_is_callable():
    assert callable(scaffold_artifact)


def test_scaffold_artifact_creates_dir_and_files(tmp_path):
    paper_id = "test-artifact-123"
    result = scaffold_artifact(paper_id, base_dir=tmp_path)

    assert isinstance(result, dict)
    assert "base_dir" in result
    base = Path(result["base_dir"])
    assert base.exists() and base.is_dir()

    expected = {"metadata.json", "knowledge.json", "summary.md", "fulltext.txt", "provenance.json"}
    created_names = {p.name for p in base.iterdir()}
    assert expected.issubset(created_names)

    # Verify knowledge.json has full B schema structure (hardcoded)
    k = json.loads((base / "knowledge.json").read_text())
    assert set(k.keys()) == set(B_SCHEMA.keys())
    core = k.get("core", {})
    assert "title" in core and "authors" in core and "doi" in core
    assert isinstance(k.get("contributions"), list)
    assert isinstance(k.get("keywords"), list)
    assert "synthesis_notes" in k
    assert "source_fulltext_hash" in k["synthesis_notes"]


def test_scaffold_artifact_accepts_metadata_and_creates_metadata_json(tmp_path):
    paper_id = "meta-test"
    custom_meta = {"id": paper_id, "created": "2026-01-01", "title": "My Paper"}
    result = scaffold_artifact(paper_id, base_dir=tmp_path, metadata=custom_meta)

    meta_path = Path(result["base_dir"]) / "metadata.json"
    loaded = json.loads(meta_path.read_text())
    assert loaded["title"] == "My Paper"
    assert loaded["id"] == paper_id
