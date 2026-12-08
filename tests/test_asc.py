import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from asc import parse_text

class ParseTextTests(unittest.TestCase):
    def test_no_front_matter_preserves_document(self):
        text = "# Plain document\n\nBody.\n"
        doc = parse_text(text)
        self.assertTrue(doc.valid)
        self.assertFalse(doc.has_front_matter)
        self.assertEqual(doc.body, text)

    def test_front_matter_and_body_are_separated_exactly(self):
        body = "\n# Heading\n\ncode sample: do-not-run\n"
        doc = parse_text("---\ntitle: Test\nformat: asc\nversion: 1\n---\n" + body)
        self.assertTrue(doc.valid)
        self.assertEqual(doc.metadata["title"], "Test")
        self.assertEqual(doc.body, body)

    def test_empty_front_matter(self):
        doc = parse_text("---\n---\nBody")
        self.assertTrue(doc.valid)
        self.assertEqual(doc.metadata, {})
        self.assertEqual(doc.body, "Body")

    def test_missing_closing_delimiter(self):
        doc = parse_text("---\ntitle: Broken\nBody")
        self.assertFalse(doc.valid)
        self.assertIn("no closing", doc.diagnostics[0].message)

    def test_malformed_yaml(self):
        doc = parse_text("---\ntitle: [unterminated\n---\nBody")
        self.assertFalse(doc.valid)
        self.assertIn("invalid YAML", doc.diagnostics[0].message)

    def test_front_matter_must_be_mapping(self):
        doc = parse_text("---\n- one\n- two\n---\nBody")
        self.assertFalse(doc.valid)
        self.assertIn("mapping", doc.diagnostics[0].message)

    def test_duplicate_keys_are_rejected(self):
        doc = parse_text("---\ntitle: First\ntitle: Second\n---\nBody")
        self.assertFalse(doc.valid)
        self.assertIn("duplicate", doc.diagnostics[0].message)

    def test_invalid_format_and_version(self):
        doc = parse_text("---\nformat: markdown\nversion: 0\n---\nBody")
        self.assertFalse(doc.valid)
        messages = [d.message for d in doc.diagnostics]
        self.assertTrue(any("format must" in x for x in messages))
        self.assertTrue(any("positive integer" in x for x in messages))

    def test_unknown_metadata_is_warning_and_preserved(self):
        doc = parse_text("---\ncustom: value\n---\nBody")
        self.assertTrue(doc.valid)
        self.assertEqual(doc.metadata["custom"], "value")
        self.assertEqual(doc.diagnostics[0].severity, "warning")

    def test_tags_and_language(self):
        self.assertFalse(parse_text("---\ntags: [one, 2]\n---\n").valid)
        self.assertFalse(parse_text("---\nlanguage: not_a_tag!\n---\n").valid)

    def test_bom_is_rejected(self):
        doc = parse_text("\ufeff# Document")
        self.assertFalse(doc.valid)
        self.assertIn("byte-order mark", doc.diagnostics[0].message)


    def test_crlf_front_matter_preserves_body_exactly(self):
        body = "\r\n# Heading\r\nBody\r\n"
        doc = parse_text("---\r\ntitle: CRLF\r\n---\r\n" + body)
        self.assertTrue(doc.valid)
        self.assertEqual(doc.metadata["title"], "CRLF")
        self.assertEqual(doc.body, body)

    def test_malformed_metadata_types_are_rejected(self):
        source = (
            "---\n"
            "title: [not, a, string]\n"
            "description: false\n"
            "author: 42\n"
            "version: true\n"
            "date: [2026, 12, 8]\n"
            "tags: not-a-list\n"
            "language: 17\n"
            "---\nBody"
        )
        doc = parse_text(source)
        self.assertFalse(doc.valid)
        messages = [item.message for item in doc.diagnostics]
        for field in ("title", "description", "author", "version", "date", "tags", "language"):
            self.assertTrue(any(field in message for message in messages), field)

    def test_valid_iso_dates_and_timestamps(self):
        for value in ("2026-12-08", "2026-12-08T13:45:00+01:00", "2026-12-08T12:45:00Z"):
            with self.subTest(value=value):
                self.assertTrue(parse_text(f"---\ndate: '{value}'\n---\n").valid)

    def test_invalid_iso_date_is_rejected(self):
        doc = parse_text("---\ndate: '2026-02-30'\n---\n")
        self.assertFalse(doc.valid)
        self.assertTrue(any("ISO 8601" in item.message for item in doc.diagnostics))

    def test_yaml_aliases_can_share_acyclic_values(self):
        doc = parse_text("---\ntags: &labels [alpha, beta]\ncustom_tags: *labels\n---\n")
        self.assertTrue(doc.valid)
        self.assertIs(doc.metadata["tags"], doc.metadata["custom_tags"])
        self.assertEqual(doc.metadata["tags"], ["alpha", "beta"])

    def test_recursive_yaml_alias_is_rejected(self):
        doc = parse_text("---\nloop: &loop\n  - *loop\n---\n")
        self.assertFalse(doc.valid)
        self.assertTrue(any("recursive metadata" in item.message for item in doc.diagnostics))


if __name__ == "__main__":
    unittest.main()
