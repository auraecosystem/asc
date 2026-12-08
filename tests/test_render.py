import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from render import render_text


class RenderTextTests(unittest.TestCase):
    def test_front_matter_is_not_rendered(self):
        html = render_text("---\ntitle: Private metadata\nformat: asc\n---\n# Visible heading")
        self.assertIn("<h1>Visible heading</h1>", html)
        self.assertNotIn("Private metadata", html)

    def test_headings_paragraphs_and_emphasis(self):
        html = render_text("# Heading\n\nA *small* and **bold** paragraph.")
        self.assertIn("<h1>Heading</h1>", html)
        self.assertIn("<em>small</em>", html)
        self.assertIn("<strong>bold</strong>", html)

    def test_ordered_and_unordered_lists(self):
        html = render_text("- alpha\n- beta\n\n1. first\n2. second")
        self.assertIn("<ul>", html)
        self.assertIn("<ol>", html)
        self.assertIn("<li>alpha</li>", html)
        self.assertIn("<li>second</li>", html)

    def test_blockquotes_and_horizontal_rules(self):
        html = render_text("> A quotation\n\n---")
        self.assertIn("<blockquote>", html)
        self.assertIn("<hr", html)

    def test_fenced_and_inline_code_are_inert(self):
        html = render_text("Use `print(1)`.\n\n```python\nimport os\n```")
        self.assertIn("<code>print(1)</code>", html)
        self.assertIn('<pre><code class="language-python">import os', html)
        self.assertNotIn("<script", html)

    def test_links_and_images(self):
        html = render_text("[site](https://example.invalid)\n\n![alt](https://example.invalid/image.png)")
        self.assertIn('href="https://example.invalid"', html)
        self.assertIn('src="https://example.invalid/image.png"', html)
        self.assertIn('alt="alt"', html)

    def test_raw_html_is_escaped(self):
        html = render_text("<script>alert(1)</script>")
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_unsafe_link_scheme_is_not_emitted(self):
        html = render_text("[bad](javascript:alert%281%29)")
        self.assertNotIn('href="javascript:', html)

    def test_invalid_front_matter_is_rejected(self):
        with self.assertRaises(ValueError):
            render_text("---\ntitle: [broken\n---\n# Body")


if __name__ == "__main__":
    unittest.main()
