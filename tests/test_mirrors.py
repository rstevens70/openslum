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
