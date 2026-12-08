# ASC

**ASC** is the Aura ecosystem repository for documenting and developing conventions around `.asc` files.

## Format direction

The initial project profile treats `.asc` as a **Markdown-compatible text document**. The extension is a filename convention; the content syntax is defined by this repository. It is not automatically AsciiDoc.

This repository also currently contains a DITA topic example (`index.DITA`) and a legacy documentation-preview script (`run.sh`). They are preserved as existing repository content; they are not the ASC syntax definition.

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
│   └── conventions.md
├── examples/
│   ├── document.asc
│   └── specification.asc
├── templates/
│   └── specification.asc
├── index.DITA
└── run.sh
```

## Scope and status

The repository currently establishes the initial written profile and examples. A parser, validator, renderer, formal conformance suite, and build pipeline are not yet implemented.

## Principles

- UTF-8, human-readable source.
- Explicit and portable metadata.
- Markdown-compatible body syntax for the initial ASC profile.
- No execution of embedded code during parsing or validation.
- Preserve existing repository content unless a deliberate migration is approved.

## Attribution

Author: Seriki walter Yakub
