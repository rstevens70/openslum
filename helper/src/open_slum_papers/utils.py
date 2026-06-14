import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any

def fetch_html(url: str, timeout: int = 15) -> str:
    headers = {"User-Agent": "open-slum-papers/0.1 (portable research helper)"}
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    return resp.text
