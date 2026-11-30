# Interactive README Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the root `README.md` interactive and scannable using screenshots, a clickable table of contents, collapsible sections, and GitHub alerts, without touching application code.

**Architecture:** Documentation-only change. The repository gains a `docs/screenshots/` directory with three PNG files, and `README.md` is rewritten to reference them. A small unittest guards that every referenced screenshot exists and that key README markers are present.

**Tech Stack:** Markdown, GitHub-flavored Markdown, Python `unittest`, browser screenshot capture.

**Spec:** `docs/superpowers/specs/2026-11-29-interactive-readme-design.md`

## Global Constraints

- Do not modify `recipe_data.py`, `ingredients.py`, `food_safety.py`, `recommendation.py`, `recipe_templates.py`, `template_recommendation.py`, `main.py`, or anything under `menuku-web/`.
- Keep fenced code blocks tagged `powershell` or `text`.
- Screenshot filenames must match README references exactly.
- All new files must be committed to `main`.

## Review Focus

- Broken image link: a README reference points to a missing file → the test must assert every `docs/screenshots/...` reference exists.
- Broken TOC anchor: a TOC link points to a missing heading → the test must assert each anchor has a matching heading.
- README drift: someone replaces a screenshot filename without updating README → the test must fail.
- Accidental code change: implementation must touch only README, screenshots, tests, and plan/spec docs → verify with `git status`.

---

### Task 1: Add screenshot assets

**Files:**
- Create: `docs/screenshots/kivy-hasil.png`
- Create: `docs/screenshots/kivy-detail.png`
- Create: `docs/screenshots/web-pwa.png`

**Interfaces:**
- Consumes: existing local screenshots in `C:\Temp\opencode\` and the live URL `https://isa-16-my-project.vercel.app`.
- Produces: three PNG files referenced by `README.md`.

- [ ] **Step 1: Create the directory**

Run: `New-Item -ItemType Directory -Force docs/screenshots`

- [ ] **Step 2: Copy Kivy screenshots**

Copy `C:\Temp\opencode\stage7d_1000x760_results0003.png` to `docs/screenshots/kivy-hasil.png`.

Copy `C:\Temp\opencode\stage7d_1000x760_popup0003.png` to `docs/screenshots/kivy-detail.png`.

- [ ] **Step 3: Capture web screenshot**

Using the browser tool, open `https://isa-16-my-project.vercel.app`, focus the tab, capture the viewport, and save it as `docs/screenshots/web-pwa.png`.

- [ ] **Step 4: Verify assets**

Run: `Get-ChildItem docs/screenshots | Select-Object Name, Length`

Expected: three PNG files with non-zero size.

- [ ] **Step 5: Commit**

```bash
git add docs/screenshots
git commit -m "dok: tambah screenshot untuk README interaktif"
```

### Task 2: Rewrite root README

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: screenshot paths from Task 1.
- Produces: interactive README consumed by GitHub and by the test in Task 3.

- [ ] **Step 1: Write the new README**

Replace `README.md` so it contains, in order:

1. Title `# MenuKu` plus a one-line description.
2. Badge line using `shields.io` static badges for Python, Kivy, and Status.
3. `## Daftar Isi` with anchor links to every `##` heading.
4. `## Tampilan` with the three screenshots using:
   - `![Tampilan hasil rekomendasi Kivy](docs/screenshots/kivy-hasil.png)`
   - `![Detail resep Kivy](docs/screenshots/kivy-detail.png)`
   - `![Tampilan web PWA](docs/screenshots/web-pwa.png)`
5. `## Tentang` with a GitHub alert:
   `> [!NOTE]` explaining the app recommends ideas, not food-safety guarantees.
6. `## Fitur Utama` with emoji-led bullet points.
7. `## Arsitektur` wrapped in `<details>`.
8. `## Cara Menjalankan` with fenced `powershell` blocks.
9. `## Cara Build Windows` with fenced `powershell` blocks.
10. `## Cara Menjalankan Pengujian` with fenced `powershell` block.
11. `## Versi Web / PWA` with the live URL.
12. `## Cara Mengganti Screenshot` with numbered steps:
    - ambil screenshot baru;
    - simpan dengan nama sama di `docs/screenshots/`;
    - commit dan push;
    - refresh GitHub;
    - jika nama file berubah, update baris `![...](docs/screenshots/nama.png)`.
13. `## Batasan` wrapped in `<details>`.
14. `## Lisensi`.

Keep every existing factual statement (25 recipes, 9 templates, 78 tests, Vercel URL, repo URL) accurate.

- [ ] **Step 2: Verify visually**

Run: `Get-Content README.md | Select-Object -First 40`

Expected: badges, Daftar Isi, and screenshot links appear near the top.

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "dok: buat README interaktif dengan TOC dan screenshot"
```

### Task 3: Add README guard test

**Files:**
- Create: `tests/test_readme.py`

**Interfaces:**
- Consumes: `README.md` and `docs/screenshots/`.
- Produces: a unittest that fails when README references a missing screenshot or lacks key markers.

- [ ] **Step 1: Write the failing test**

```python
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
        refs = re.findall(r"!\[[^\]]*\]\((docs/screenshots/[^)]+)\)", text)
        self.assertEqual(len(refs), 3)
        for ref in refs:
            self.assertTrue((ROOT / ref).exists(), ref)

    def test_toc_anchors_have_headings(self):
        text = README.read_text(encoding="utf-8")
        anchors = re.findall(r"\]\(#([a-z0-9-]+)\)", text)
        headings = set()
        for line in text.splitlines():
            if line.startswith("## "):
                headings.add(re.sub(r"[^a-z0-9 -]", "", line[3:].lower()).replace(" ", "-"))
        for anchor in anchors:
            self.assertIn(anchor, headings, anchor)
```

- [ ] **Step 2: Run the test to verify it passes after Task 2**

Run: `.\\.venv\\Scripts\\python.exe -m unittest tests.test_readme -v`

Expected: 3 tests, OK.

- [ ] **Step 3: Run the full suite**

Run: `.\\.venv\\Scripts\\python.exe -m unittest discover -s tests -t . -v`

Expected: 81 tests, OK.

- [ ] **Step 4: Commit and push**

```bash
git add tests/test_readme.py
git commit -m "test: jaga README interaktif tetap valid"
git push origin main
```
