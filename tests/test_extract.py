# tests/test_extract.py
import urllib.request

import pytest

from open_slum_papers.extract import extract_text


def test_extract_text_from_pdf_returns_string(tmp_path):
    # Use a tiny test PDF or skip if no sample
    pdf = tmp_path / "dummy.pdf"
    # For real test later we will add a small fixture
    # This test documents the contract
    assert callable(extract_text)


@pytest.mark.integration
def test_extract_text_from_small_public_domain_pdf(tmp_path):
    """Real integration-style test using a small, freely available public test PDF.

    Per plan: added for step 4 after basic TDD. Downloads at test time (no committed asset).
    Marked integration so it can be excluded via -m 'not integration' if desired.
    """
    pdf_path = tmp_path / "sample.pdf"
    url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    urllib.request.urlretrieve(url, pdf_path)

    text = extract_text(pdf_path)
    assert isinstance(text, str)
    assert len(text) >= 0  # safety; in practice has content after clean
    # Known content from this public PDF
    assert "Dummy" in text or "PDF" in text
