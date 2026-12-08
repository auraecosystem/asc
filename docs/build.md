I checked the auraecosystem GitHub organization for an existing ASC repository. No matching repository was returned.

Proposed repository: auraecosystem/Asc

Purpose: A dedicated home for .asc documents, beginning with the Markdown-based .asc convention used by Lmlm-package.

Proposed structure

Asc/
├── README.md
├── LICENSE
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
├── tools/
└── tests/

Initial design decisions

* .asc remains the file extension.
* Markdown is the initial document syntax.
* Define metadata, front matter, validation and rendering conventions.
* Keep the format independent of LMLM while allowing LMLM integration.

Creation blocked

The connected GitHub tools currently available to me do not expose repository creation. I have not created a repository or modified any existing repository.

The next step is to create Asc under auraecosystem and initialize it with this structure.
