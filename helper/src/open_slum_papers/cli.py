"""slum-papers: minimal argparse CLI for open-slum-papers helper.

Entry point for the console script declared in pyproject.toml:
    slum-papers = "open_slum_papers.cli:main"

Supports:
- live-mirrors [--json]
- extract --pdf <path> [--out <file>]
- download --url <url> --out <dir> [--filename <name>]
- scaffold --id <paper-id> --out <base> [--metadata <json-str>]

Uses only stdlib (argparse, json, sys, pathlib). Dispatches to the
library functions. Graceful errors -> stderr + non-zero exit.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from .artifact import scaffold_artifact
from .download import download_pdf
from .extract import extract_text
from .mirrors import get_live_mirrors


def _pretty_print_mirrors(mirrors: List[Dict[str, Any]]) -> None:
    if not mirrors:
        print("(no mirrors)")
        return
    for m in mirrors:
        service = m.get("service", "unknown")
        status = m.get("status", m.get("up", "unknown"))
        print(f"{service}: {status}")
        for url in m.get("mirrors", []):
            print(f"  - {url}")


def main(argv: Optional[List[str]] = None) -> None:
    """CLI entry point. Parses args and dispatches.

    If called with argv (for tests), uses that instead of sys.argv[1:].
    On success: prints results and returns (exit 0 from script).
    On failure: prints to stderr and calls sys.exit(1).
    """
    parser = argparse.ArgumentParser(
        prog="slum-papers",
        description="Tiny portable helper for open-slum paper workflows (mirrors, download, extract, B-artifacts).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # live-mirrors
    live = subparsers.add_parser(
        "live-mirrors", help="List currently live mirrors from open-slum.org (with fallback)"
    )
    live.add_argument(
        "--json", action="store_true", help="Emit machine-readable JSON instead of pretty text"
    )

    # extract
    ext = subparsers.add_parser("extract", help="Extract text content from a PDF")
    ext.add_argument("--pdf", required=True, help="Path to the input PDF file")
    ext.add_argument(
        "--out",
        help="Optional path to write extracted text (default: print to stdout)",
    )

    # download
    dl = subparsers.add_parser("download", help="Stream-download a PDF to a directory")
    dl.add_argument("--url", required=True, help="Direct URL to the PDF")
    dl.add_argument("--out", required=True, help="Directory to save the downloaded file into")
    dl.add_argument(
        "--filename",
        default="source.pdf",
        help='Filename inside --out (default: "source.pdf")',
    )

    # scaffold
    scaf = subparsers.add_parser(
        "scaffold", help="Create a skeleton B-style artifact directory for a paper"
    )
    scaf.add_argument("--id", required=True, dest="paper_id", help="Paper identifier / slug (used as dir name)")
    scaf.add_argument(
        "--out", default="papers-memory", help='Base directory (default: "papers-memory")'
    )
    scaf.add_argument(
        "--metadata",
        help='Optional JSON string for metadata.json (e.g. \'{"title": "Foo"}\')',
    )

    args = parser.parse_args(argv)

    try:
        if args.command == "live-mirrors":
            mirrors = get_live_mirrors()
            if args.json:
                print(json.dumps(mirrors, indent=2))
            else:
                _pretty_print_mirrors(mirrors)

        elif args.command == "extract":
            text = extract_text(args.pdf)
            if args.out:
                out_path = Path(args.out)
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_text(text, encoding="utf-8")
                print(f"Wrote extracted text to {out_path}", file=sys.stderr)
            else:
                print(text)

        elif args.command == "download":
            prov = download_pdf(args.url, args.out, args.filename)
            print(json.dumps(prov, indent=2))

        elif args.command == "scaffold":
            meta: Optional[Dict[str, Any]] = None
            if args.metadata:
                try:
                    meta = json.loads(args.metadata)
                except json.JSONDecodeError as je:
                    raise ValueError(f"Invalid --metadata JSON: {je}") from je
            result = scaffold_artifact(args.paper_id, args.out, metadata=meta)
            print(json.dumps(result, indent=2))

        else:
            # Should be unreachable
            raise RuntimeError(f"Unknown command: {args.command}")

    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
