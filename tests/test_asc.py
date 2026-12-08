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

if __name__ == "__main__":
    unittest.main()
