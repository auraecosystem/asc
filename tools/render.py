"""Safe HTML renderer for the ASC Markdown profile."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from markdown_it import MarkdownIt

try:
    from .asc import parse_text
except ImportError:  # Direct execution: python tools/render.py
    from asc import parse_text


def _markdown_renderer() -> MarkdownIt:
    """Build a renderer with raw HTML and non-core extensions disabled."""
    return MarkdownIt(
        "commonmark",
        {
            "html": False,
            "linkify": False,
            "typographer": False,
            "breaks": False,
        },
    )


def render_text(source: str) -> str:
    """Parse an ASC document and render its body as a safe HTML fragment.

    Front matter is metadata and is never included in the rendered output.
    Invalid front matter raises ValueError. Raw HTML is escaped as text by
    the Markdown engine; embedded code is rendered, never executed.
    """
    document = parse_text(source)
    errors = [item for item in document.diagnostics if item.severity == "error"]
    if errors:
        raise ValueError("; ".join(str(item) for item in errors))
    return _markdown_renderer().render(document.body)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Render an ASC document body as a safe HTML fragment."
    )
    parser.add_argument("file", help="ASC input file")
    parser.add_argument(
        "-o", "--output", help="write HTML to this file instead of stdout"
    )
    args = parser.parse_args(argv)

    try:
        source = Path(args.file).read_text(encoding="utf-8")
        html = render_text(source)
        if args.output:
            Path(args.output).write_text(html, encoding="utf-8")
        else:
            sys.stdout.write(html)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"asc-render: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
