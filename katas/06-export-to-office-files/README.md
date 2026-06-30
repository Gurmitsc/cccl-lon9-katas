# 06. Export the announcement to Word, PDF & Excel

Have Claude Code turn your announcement into all three — and meet **Skills**, the feature that makes
Claude reliably good at producing real Office files.

**Difficulty:** 🟡 Intermediate · **Time:** ~20 min · **Concepts:** Skills, real Office files (`.docx` / `.pdf` / `.xlsx`), matching format to content

## Goal

From the announcement, produce three shareable files:

- `announcement.docx` — a Word document of the announcement
- `announcement.pdf` — a PDF of the announcement
- `event-details.xlsx` — an Excel sheet of the *structured* details (key facts + the agenda as a table)

Match the format to the content: prose → Word/PDF; structured data → Excel.

## Setup

Install the document skills first (not bundled with Claude Code):

    /plugin marketplace add anthropics/skills
    /plugin install document-skills@anthropic-agent-skills

No skills installed? The kata still works via a local-tools fallback (pandoc / python-docx, openpyxl, reportlab).

## Steps

1. **Word:** "Create `announcement.docx` from `announcement.md`." Watch whether it invokes a **skill**. Open it.
2. **PDF:** "Create `announcement.pdf` from the announcement." Open it.
3. **Excel:** "Create `event-details.xlsx` from `event-details.md` — key facts on one sheet, the agenda as a `Time | Item` table on another."
4. **Open each file** to confirm it looks right. If something's off, tell Claude and have it regenerate.

## Success criteria

- [ ] `announcement.docx` opens **formatted** (a heading + paragraphs, not one run-on line).
- [ ] `announcement.pdf` opens on one clean page.
- [ ] `event-details.xlsx` has the facts and agenda **in real cells** (the agenda is rows of `Time | Item`).
- [ ] You noticed **a skill being used** (or understood the fallback your machine used).
- [ ] Every fact matches the source files — nothing invented.
