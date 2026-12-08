"""ASC parser and metadata validator."""
from __future__ import annotations
import argparse, re, sys
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Any
import yaml

class DuplicateKeyError(yaml.YAMLError):
    pass

class UniqueKeyLoader(yaml.SafeLoader):
    pass

def _construct_mapping(loader, node, deep=False):
    loader.flatten_mapping(node)
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in result
        except TypeError as exc:
            raise yaml.constructor.ConstructorError("while constructing a mapping", node.start_mark, "found an unhashable key", key_node.start_mark) from exc
        if duplicate:
            raise DuplicateKeyError(f"duplicate metadata key {key!r} at line {key_node.start_mark.line + 1}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result

UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)
KNOWN_KEYS = {"title", "format", "version", "description", "author", "date", "tags", "language"}
LANGUAGE_TAG = re.compile(r"^[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*$")

@dataclass(frozen=True)
class Diagnostic:
    severity: str
    message: str
    line: int | None = None
    def __str__(self):
        prefix = f"line {self.line}: " if self.line is not None else ""
        return f"{self.severity}: {prefix}{self.message}"

@dataclass
class Document:
    metadata: dict[str, Any] = field(default_factory=dict)
    body: str = ""
    has_front_matter: bool = False
    diagnostics: list[Diagnostic] = field(default_factory=list)
    @property
    def valid(self):
        return not any(d.severity == "error" for d in self.diagnostics)

def _yaml_line(error):
    mark = getattr(error, "problem_mark", None)
    return mark.line + 2 if mark is not None else None

def _has_recursive_structure(value: Any, active=None, complete=None) -> bool:
    """Return True for cyclic YAML containers; shared, acyclic aliases are allowed."""
    if not isinstance(value, (dict, list, tuple, set)):
        return False
    active = set() if active is None else active
    complete = set() if complete is None else complete
    identity = id(value)
    if identity in active:
        return True
    if identity in complete:
        return False
    active.add(identity)
    values = list(value.keys()) + list(value.values()) if isinstance(value, dict) else value
    if any(_has_recursive_structure(item, active, complete) for item in values):
        return True
    active.remove(identity)
    complete.add(identity)
    return False

def parse_text(source: str) -> Document:
    """Parse ASC text; body content is retained and never executed."""
    if source.startswith("\ufeff"):
        return Document(diagnostics=[Diagnostic("error", "UTF-8 byte-order mark is not permitted")])
    lines = source.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return Document(body=source)
    end = next((i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---"), None)
    if end is None:
        return Document(diagnostics=[Diagnostic("error", "front matter opening delimiter has no closing ---", 1)])
    body = "".join(lines[end + 1:])
    try:
        metadata = yaml.load("".join(lines[1:end]), Loader=UniqueKeyLoader)
    except yaml.YAMLError as exc:
        return Document(body=body, has_front_matter=True, diagnostics=[Diagnostic("error", f"invalid YAML front matter: {exc}", _yaml_line(exc))])
    if metadata is None:
        metadata = {}
    if not isinstance(metadata, dict):
        return Document(body=body, has_front_matter=True, diagnostics=[Diagnostic("error", "front matter must be a YAML mapping", 2)])
    if _has_recursive_structure(metadata):
        return Document(body=body, has_front_matter=True, diagnostics=[Diagnostic("error", "YAML aliases must not create recursive metadata structures")])
    doc = Document(metadata=metadata, body=body, has_front_matter=True)
    doc.diagnostics.extend(validate_metadata(metadata))
    return doc

def validate_metadata(metadata: dict[str, Any]) -> list[Diagnostic]:
    out = []
    for key in metadata:
        if not isinstance(key, str):
            out.append(Diagnostic("error", "metadata keys must be strings"))
        elif key not in KNOWN_KEYS:
            out.append(Diagnostic("warning", f"unknown metadata key {key!r}; it will be preserved"))
    for key in ("title", "description", "author"):
        if key in metadata and not isinstance(metadata[key], str):
            out.append(Diagnostic("error", f"{key} must be a string"))
    if "format" in metadata and metadata["format"] != "asc":
        out.append(Diagnostic("error", "format must be 'asc' when supplied"))
    if "version" in metadata:
        value = metadata["version"]
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            out.append(Diagnostic("error", "version must be a positive integer"))
    if "date" in metadata:
        value = metadata["date"]
        if not isinstance(value, (date, datetime)):
            try:
                if not isinstance(value, str):
                    raise ValueError
                try:
                    datetime.fromisoformat(value.replace("Z", "+00:00"))
                except ValueError:
                    date.fromisoformat(value)
            except ValueError:
                out.append(Diagnostic("error", "date must be an ISO 8601 date or timestamp"))
    if "tags" in metadata and (not isinstance(metadata["tags"], list) or any(not isinstance(x, str) for x in metadata["tags"])):
        out.append(Diagnostic("error", "tags must be a list of strings"))
    if "language" in metadata and (not isinstance(metadata["language"], str) or not LANGUAGE_TAG.fullmatch(metadata["language"])):
        out.append(Diagnostic("error", "language must be a BCP 47-style language tag"))
    return out

def parse_file(path: str | Path) -> Document:
    try:
        return parse_text(Path(path).read_text(encoding="utf-8"))
    except UnicodeDecodeError as exc:
        return Document(diagnostics=[Diagnostic("error", f"file is not valid UTF-8: {exc}")])
    except OSError as exc:
        return Document(diagnostics=[Diagnostic("error", f"cannot read file: {exc}")])

def main(argv=None) -> int:
    cli = argparse.ArgumentParser(description="Validate Markdown-compatible ASC front matter.")
    cli.add_argument("files", nargs="+", help="ASC files to validate")
    args = cli.parse_args(argv)
    failed = False
    for name in args.files:
        doc = parse_file(name)
        for diagnostic in doc.diagnostics:
            print(f"{name}: {diagnostic}", file=sys.stderr if diagnostic.severity == "error" else sys.stdout)
        if doc.valid:
            print(f"{name}: valid")
        else:
            failed = True
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
