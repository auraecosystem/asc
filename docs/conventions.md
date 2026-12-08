# ASC Authoring Conventions

## File naming

- Use the `.asc` extension for ASC documents.
- Prefer lowercase kebab-case filenames.
- Use descriptive, stable filenames.

## Metadata

Use front matter when machine-readable metadata is useful. Recommended starter:

```yaml
---
title: Document title
format: asc
version: 1
description: Short description
author: Seriki walter Yakub
---
```

## Headings

- Use one top-level heading for the document title.
- Avoid skipping heading levels without a structural reason.
- Keep headings concise and descriptive.

## Links and assets

Prefer relative links for files in the same repository. Use descriptive link text.

## Code and security

Treat code examples as inert documentation. Label fenced code blocks with their language where practical. Never embed secrets or credentials.

## Change management

When changing syntax or metadata semantics, update the specification, examples, and tests together. Document compatibility impact.
