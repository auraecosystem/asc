# ASC Specification

**Status:** Initial draft  
**File extension:** `.asc`  
**Initial syntax profile:** Markdown-compatible  
**Specification version:** 0.1.0

## 1. Scope

ASC defines a portable text-document convention using the `.asc` extension. The initial profile uses Markdown-compatible body syntax and optional YAML front matter.

The extension alone does not define a grammar. ASC behavior is defined by this specification and its referenced documents.

## 2. Design principles

1. Human-readable source.
2. Plain-text storage and version-control compatibility.
3. Explicit metadata rather than implicit filename semantics.
4. Predictable parsing and rendering.
5. Backward-compatible evolution wherever practical.
6. No execution of embedded content during parsing, validation, or rendering.

## 3. Document model

An ASC document consists of optional YAML front matter followed by a Markdown-compatible body. Front matter, when present, must be at the beginning of the file and enclosed by delimiter lines containing exactly `---`.

Documents without front matter are permitted.

## 4. Metadata

The initial profile recognizes these optional keys:

- `title`: human-readable title.
- `format`: must be `asc` when supplied.
- `version`: positive integer profile version.
- `description`: short description.
- `author`: author attribution.
- `date`: ISO 8601 date or timestamp.
- `tags`: list of strings.
- `language`: BCP 47 language tag.

Unknown metadata keys should be preserved by editing tools. Validators should warn rather than reject unknown keys by default.

## 5. Body syntax

The body follows the supported Markdown-compatible syntax described in [Syntax](docs/syntax.md). The reference renderer supports headings, paragraphs, emphasis, lists, blockquotes, code, links, images, and thematic breaks. Tables and other Markdown extensions are outside the reference renderer's core profile.

## 6. Parsing and safety

A parser or validator:

- MUST treat the document as data.
- MUST NOT execute code blocks, scripts, shell commands, or embedded expressions.
- MUST report malformed front matter clearly.
- MUST reject duplicate keys in front matter mappings.
- MAY accept YAML anchors and aliases for shared acyclic values; recursive or cyclic metadata structures MUST be rejected.
- MUST preserve body content during metadata-only edits.
- SHOULD report source locations for diagnostics.
- SHOULD impose configurable document-size and resource limits.

The reference renderer MUST disable raw HTML passthrough and MUST NOT emit unsafe link schemes as active links.

## 7. Rendering

The reference renderer produces an HTML fragment from the document body; front matter is not rendered. Unsupported extensions are not treated as ASC-specific syntax. Renderers MUST NOT execute embedded content.

Applications embedding the fragment in a larger page remain responsible for deployment-level controls such as Content Security Policy.

## 8. Versioning

The specification uses semantic versioning. Incompatible parsing or interpretation changes require a major version increment. Additive metadata or clarifications may use a minor or patch increment.

## 9. Conformance

A conforming ASC document uses UTF-8 text, valid optional front matter, and the documented Markdown-compatible body syntax. Its meaning must not depend on executing embedded content.

## 10. Implementation status

This repository contains the written profile, a Python reference parser and metadata validator, a safe HTML-fragment renderer, and unit tests. Full CommonMark conformance and Markdown extensions remain outside the current renderer profile.
