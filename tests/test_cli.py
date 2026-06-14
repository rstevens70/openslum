# tests/test_cli.py
"""Tests for the slum-papers CLI (Task 5).

Uses a mix of direct main() calls (with capsys for output capture)
and subprocess for smoke/integration testing of the entrypoint.

Follows patterns from other tests: minimal, some marked integration for net.
"""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

import pytest

from open_slum_papers.cli import main


def test_cli_module_is_importable_and_main_callable():
    """Smoke: module and main entrypoint exist and are callable."""
    assert callable(main)


def test_cli_top_level_help(capsys):
    """Top-level --help works and lists subcommands."""
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "slum-papers" in out or "usage" in out.lower()
    for cmd in ["live-mirrors", "extract", "download", "scaffold"]:
        assert cmd in out


def test_cli_subcommand_help(capsys):
    """Each subcommand has its own --help."""
    for sub in ["live-mirrors", "extract", "download", "scaffold"]:
        with pytest.raises(SystemExit) as exc:
            main([sub, "--help"])
        assert exc.value.code == 0
        out = capsys.readouterr().out
        assert sub in out


@pytest.mark.integration
def test_cli_live_mirrors_json(capsys):
    """live-mirrors --json emits valid JSON list (integration: may hit network or fallback)."""
    main(["live-mirrors", "--json"])
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert isinstance(data, list)
    # If results (fallback or live), check shape minimally
    if data:
        m = data[0]
        assert "service" in m
        assert "mirrors" in m or "status" in m


def test_cli_scaffold_happy_path(tmp_path, capsys):
    """scaffold --id --out creates the expected skeleton (no network)."""
    paper_id = "test-cli-scaffold-123"
    main(["scaffold", "--id", paper_id, "--out", str(tmp_path)])
    base = tmp_path / paper_id
    assert base.is_dir()
    expected_files = {"metadata.json", "knowledge.json", "summary.md", "fulltext.txt", "provenance.json"}
    created = {p.name for p in base.iterdir()}
    assert expected_files.issubset(created)
    out = capsys.readouterr().out
    # We print JSON result containing base_dir
    assert paper_id in out or str(base) in out


def test_cli_scaffold_with_metadata_json_string(tmp_path):
    """scaffold accepts optional --metadata as JSON string."""
    paper_id = "cli-meta-test"
    meta_json = '{"id": "cli-meta-test", "title": "CLI Metadata Paper", "year": 2026}'
    main(["scaffold", "--id", paper_id, "--out", str(tmp_path), "--metadata", meta_json])
    meta_path = tmp_path / paper_id / "metadata.json"
    loaded = json.loads(meta_path.read_text())
    assert loaded.get("title") == "CLI Metadata Paper"
    assert loaded.get("year") == 2026


@pytest.mark.integration
def test_cli_extract_from_public_pdf(tmp_path, capsys):
    """extract --pdf <path> prints text (integration: fetches tiny public PDF at runtime)."""
    pdf_path = tmp_path / "sample.pdf"
    url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    urllib.request.urlretrieve(url, pdf_path)

    main(["extract", "--pdf", str(pdf_path)])
    out = capsys.readouterr().out
    assert isinstance(out, str)
    assert len(out) >= 0
    assert "Dummy" in out or "PDF" in out


@pytest.mark.integration
def test_cli_extract_writes_to_out(tmp_path, capsys):
    """extract --pdf ... --out <file> writes text to file instead of stdout."""
    pdf_path = tmp_path / "sample2.pdf"
    out_txt = tmp_path / "extracted.txt"
    url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    urllib.request.urlretrieve(url, pdf_path)

    main(["extract", "--pdf", str(pdf_path), "--out", str(out_txt)])
    assert out_txt.exists()
    content = out_txt.read_text(encoding="utf-8")
    assert "Dummy" in content or "PDF" in content
    # Confirmation should go to stderr
    err = capsys.readouterr().err
    assert "Wrote" in err or str(out_txt) in err


@pytest.mark.integration
def test_cli_download_smoke(tmp_path, capsys):
    """download --url --out succeeds and prints provenance JSON (integration)."""
    url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    main(["download", "--url", url, "--out", str(tmp_path)])
    local = tmp_path / "source.pdf"
    assert local.exists()
    assert local.stat().st_size > 0
    out = capsys.readouterr().out
    # We emit JSON result for download
    prov = json.loads(out)
    assert prov.get("url") == url
    assert "local_path" in prov
    assert Path(prov["local_path"]).exists()


def test_cli_error_nonzero_exit_on_bad_pdf(capsys):
    """Runtime failure (bad path to extract) exits non-zero and writes to stderr."""
    with pytest.raises(SystemExit) as exc:
        main(["extract", "--pdf", "/this/does/not/exist/anywhere.pdf"])
    assert exc.value.code != 0
    err = capsys.readouterr().err
    assert "Error" in err or "No such file" in err or "file" in err.lower()


def test_cli_via_subprocess_help():
    """Smoke the installed console script entry via python -m (integration of packaging)."""
    result = subprocess.run(
        [sys.executable, "-m", "open_slum_papers.cli", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    stdout = result.stdout
    assert "live-mirrors" in stdout
    assert "scaffold" in stdout


def test_cli_via_subprocess_scaffold(tmp_path):
    """End-to-end CLI via subprocess for a non-network happy path."""
    paper_id = "subprocess-scaffold-test"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "open_slum_papers.cli",
            "scaffold",
            "--id",
            paper_id,
            "--out",
            str(tmp_path),
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    base = tmp_path / paper_id
    assert (base / "knowledge.json").exists()
    # stdout should contain result JSON
    assert paper_id in result.stdout or "base_dir" in result.stdout
