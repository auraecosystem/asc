# ASC Syntax Profile 0.1

The ASC body uses a conservative Markdown-compatible syntax profile. The
reference HTML renderer implements the CommonMark core constructs listed
below. This is an implementation profile, not a claim of complete
CommonMark conformance by every ASC consumer.

## Supported by the reference renderer

- ATX headings (levels 1 through 6).
- Paragraphs and soft line breaks.
- Emphasis and strong emphasis.
- Ordered and unordered lists.
- Blockquotes.
- Fenced code blocks and inline code.
- Links and images.
- Thematic breaks (horizontal rules).

## Not included in the core renderer

- Tables, task lists, footnotes, math, diagrams, and other extensions.
- Raw HTML passthrough.
- Automatic linkification and typographic substitutions.

Unsupported extension syntax is not interpreted as an ASC extension. It
remains subject to the base Markdown parser's ordinary text/block behavior.

## Code blocks and raw HTML

Code fences are documentation content. A consumer MUST NOT execute their
contents during parsing, validation, or rendering.

The reference renderer disables raw HTML. HTML-looking source is emitted as
escaped text rather than active markup. The renderer does not execute scripts,
shell commands, or embedded expressions.

## Links

The reference renderer uses the Markdown engine's built-in URL validation.
Unsafe URL schemes are not emitted as active links. Applications embedding
rendered output in a larger page remain responsible for their page-level
Content Security Policy and other deployment controls.

## YAML front matter

Front matter is YAML between the opening and closing delimiter lines. It is
metadata, not executable configuration. Consumers should reject malformed
YAML and avoid implicit type coercion when preserving metadata.
