# tests/test_download.py
from pathlib import Path

import pytest

from open_slum_papers.download import download_pdf


def test_download_pdf_is_callable():
    assert callable(download_pdf)


@pytest.mark.integration
def test_download_pdf_from_tiny_public_url(tmp_path):
    """Integration test using a tiny public domain PDF (same as test_extract).
    Per task: marked integration for optional exclusion via -m 'not integration'.
    """
    url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    out_dir = tmp_path
    prov = download_pdf(url, out_dir, filename="source.pdf")

    assert isinstance(prov, dict)
    assert prov.get("url") == url
    assert "local_path" in prov
    local = Path(prov["local_path"])
    assert local.exists()
    assert local.name == "source.pdf"
    assert "timestamp" in prov
    assert "size" in prov
    assert isinstance(prov["size"], int) and prov["size"] > 0
    assert local.stat().st_size == prov["size"]
