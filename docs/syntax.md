# ASC Syntax Profile 0.1

The ASC body uses a conservative Markdown-compatible syntax profile.

## Core constructs

- ATX headings (`#` through `######`).
- Paragraphs and line breaks.
- Emphasis and strong emphasis.
- Ordered and unordered lists.
- Blockquotes.
- Fenced code blocks and inline code.
- Links and images.
- Horizontal rules.
- Tables, where supported by the selected Markdown implementation.

## Code blocks

Code fences are documentation content. A consumer MUST NOT execute their contents during parsing, validation, or rendering.

## Raw HTML

Raw HTML support is implementation-defined. Consumers may disable it. Renderers that allow raw HTML should sanitize it according to their threat model.

## Extensions

Task lists, footnotes, math, and diagrams are not required by profile 0.1. Documents using them should remain understandable when extensions are unavailable.

## YAML front matter

Front matter is YAML between the opening and closing delimiter lines. It is metadata, not executable configuration. Consumers should reject malformed YAML and avoid implicit type coercion when preserving metadata.
