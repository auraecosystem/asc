# ASC

**ASC** is the Aura ecosystem repository for documenting and developing conventions around `.asc` files.

## Format direction

The initial project profile treats `.asc` as a **Markdown-compatible text document**. The extension is a filename convention; the content syntax is defined by this repository. It is not automatically AsciiDoc.

## Documentation

- [ASC specification](SPECIFICATION.md)
- [Format definition](docs/format.md)
- [Syntax profile](docs/syntax.md)
- [Authoring conventions](docs/conventions.md)

## Repository layout

```text
.
├── README.md
├── SPECIFICATION.md
├── docs/
│   ├── format.md
│   ├── syntax.md
│   ├── conventions.md
│   └── build.asc
├── examples/
├── templates/
├── tools/
│   ├── asc.py
│   └── render.py
├── tests/
│   ├── test_asc.py
│   └── test_render.py
├── requirements.txt
├── index.DITA
└── .bashrc
```

## Install and use

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Validate front matter and document structure:

```bash
python tools/asc.py path/to/document.asc
```

Render the document body as an HTML fragment to standard output:

```bash
python tools/render.py path/to/document.asc
```

Write the rendered fragment to a file:

```bash
python tools/render.py path/to/document.asc --output output.html
```

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

## Renderer profile and safety

The reference renderer supports headings, paragraphs, emphasis, lists, blockquotes, fenced and inline code, links, images, and horizontal rules. It disables raw HTML passthrough and uses the Markdown engine's URL validation. Front matter is not included in rendered output. Code blocks are displayed as text and are never executed.

Tables, task lists, footnotes, math, diagrams, and full CommonMark conformance are not part of the current renderer profile.

## Principles

- UTF-8, human-readable source.
- Explicit and portable metadata.
- Markdown-compatible body syntax.
- No execution of embedded code during parsing, validation, or rendering.
- Preserve existing repository content unless a deliberate migration is approved.

## Attribution

Author: Seriki walter Yakub
