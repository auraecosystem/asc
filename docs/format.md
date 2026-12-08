# ASC Document Format

An ASC file is a UTF-8 text document with the `.asc` extension. The initial ASC profile consists of optional YAML front matter followed by a Markdown-compatible body.

**The extension is a project convention, not a syntax declaration.** An `.asc` file in this repository is interpreted according to the ASC profile, not automatically as AsciiDoc.

## Document structure

```markdown
---
title: Document title
format: asc
version: 1
---

# Document title

Markdown-compatible content.
```

Front matter is optional. If present, it must be the first content in the file and must have opening and closing `---` delimiter lines.

## Encoding

- UTF-8 is required.
- A byte-order mark is not permitted by the current reference parser.
- LF is recommended.
- A final newline is recommended.

## Metadata preservation

Tools should preserve metadata keys they do not understand and avoid rewriting unrelated body text.

## Normative language

MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY express requirement levels in this specification.
