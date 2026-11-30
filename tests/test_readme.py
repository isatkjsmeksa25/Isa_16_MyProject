import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


class ReadmeTests(unittest.TestCase):
    def test_readme_has_interactive_markers(self):
        text = README.read_text(encoding="utf-8")
        self.assertIn("## Daftar Isi", text)
        self.assertIn("<details>", text)
        self.assertIn("> [!NOTE]", text)
        self.assertIn("Cara Mengganti Screenshot", text)

    def test_all_screenshot_references_exist(self):
        text = README.read_text(encoding="utf-8")
        text_without_inline_code = re.sub(r"`[^`]*`", "", text)
        refs = re.findall(
            r"!\[[^\]]*\]\((docs/screenshots/[^)]+)\)",
            text_without_inline_code,
        )
        self.assertEqual(len(refs), 3)
        for ref in refs:
            self.assertTrue((ROOT / ref).exists(), ref)

    def test_toc_anchors_have_headings(self):
        text = README.read_text(encoding="utf-8")
        anchors = re.findall(r"\]\(#([a-z0-9-]+)\)", text)
        headings = set()
        for line in text.splitlines():
            if line.startswith("## "):
                slug = re.sub(r"[^a-z0-9 -]", "", line[3:].lower())
                headings.add(slug.replace(" ", "-"))
        for anchor in anchors:
            self.assertIn(anchor, headings, anchor)


if __name__ == "__main__":
    unittest.main()
