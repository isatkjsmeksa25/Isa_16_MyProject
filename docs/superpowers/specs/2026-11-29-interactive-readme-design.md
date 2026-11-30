# Interactive README Design

## Intent

Make the repository README easier to scan and more "alive", following the
pattern in the YouTube short: embedded screenshots, highlighted code blocks,
an interactive table of contents, and collapsible sections.

## Goals

- Keep one root `README.md`.
- Add a table of contents with working anchors.
- Add status badges and section emoji.
- Add three screenshots stored inside the repo.
- Use `<details>` for long sections.
- Use GitHub alerts for notes and tips.
- Document how to replace a screenshot.

## Non-goals

- Do not change application code.
- Do not change `menuku-web` code.
- Do not change recommendation logic or safety rules.

## Constraints

- Existing fenced code blocks already use `powershell` and `text`, so GitHub
  syntax highlighting is retained.
- Screenshot files must live in the repository so GitHub can render them.
- Screenshot filenames must be referenced exactly from `README.md`.

## Approaches considered

1. **Refresh root README only** — chosen. Smallest change; one file plus
   screenshot assets. Fits the request.
2. README plus separate docs page — rejected; adds navigation friction.
3. Root README plus web README — rejected for now; can be a follow-up.

## Decisions

- Three screenshot files: `kivy-hasil.png`, `kivy-detail.png`, `web-pwa.png`.
- Directory: `docs/screenshots/`.
- README replacement instructions are written inside the README itself.
