import requests
from pathlib import Path
from typing import Dict, Any
import time

def download_pdf(url: str, out_dir: str | Path, filename: str = "source.pdf") -> Dict[str, Any]:
    """Download a PDF from url into out_dir/filename. Returns basic provenance dict."""
    out_path = Path(out_dir) / filename
    out_path.parent.mkdir(parents=True, exist_ok=True)
    headers = {"User-Agent": "open-slum-papers/0.1 (portable research helper)"}
    resp = requests.get(url, headers=headers, timeout=60, stream=True)
    resp.raise_for_status()
    with open(out_path, "wb") as f:
        for chunk in resp.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
    return {
        "url": url,
        "local_path": str(out_path),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "size": out_path.stat().st_size,
    }
