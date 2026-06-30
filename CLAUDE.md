# CLAUDE.md — CCCL LON9 Kata Workshop

This file is read automatically by Claude Code at the start of every session.

## What this project is

A hands-on kata workshop for the **Central London Claude Code Community (CCCL) LON9** event —
29 June 2026, Vonage office, Shoreditch, London.

Each kata is a short, focused exercise (under 15 min) teaching one Claude Code concept.
The katas are designed to be done live in the workshop, in order, by non-developers.

**GitHub repo:** https://github.com/Gurmitsc/cccl-lon9-katas
**GitHub user:** Gurmitsc
**Event RSVP:** https://luma.com/cccl.lon9

## Folder structure

```
katas/
  NN-kata-name/        # two-digit prefix, kebab-case name
    README.md          # kata instructions (always present)
    announcement.md    # source content (where relevant)
    announcement.html  # generated HTML poster (where relevant)
    variants/          # parallel subagent outputs (kata 04)
README.md              # root index of all katas
CLAUDE.md              # this file
.gitignore             # excludes .claude/ and temp files
```

Katas completed so far: **01 through 07** (07 = this one).

## Platform & tools

- **OS:** Windows 10, shell is bash via Claude Code
- **Open files/URLs:** `start "path or URL"` (not `open`)
- **Python:** Available via `uv`. Always run scripts as:
  `uv run --system-certs script.py`
  (plain `pip` and `python -m pip` do not work in this environment)
- **gh CLI:** Installed but **not on PATH** in this shell. Always use the full path:
  `"/c/Program Files/GitHub CLI/gh.exe"`
- **git:** On PATH and working normally

## Standing rules

1. **Never `git push` or open a PR without asking first.** Always confirm before any action visible on GitHub.
2. **HTML files must be self-contained** — inline CSS only, no external fonts, CDNs, or asset URLs. Must render offline.
3. **Do not do a kata unprompted.** Set up kata files when asked, but wait for explicit instruction before completing the kata steps.
4. **Do not create `.docx`, `.pdf`, or `.xlsx` files** unless the user explicitly asks for them.
5. **Do not invent event facts.** All announcements must match source files exactly — no details that aren't in the source.
6. **Commits:** Stage specific files by name, never `git add -A`. Write clear, descriptive commit messages.

## Kata content — key facts

All announcements are for the same event:
- **Name:** Central London | LON9 CCCL — Claude Code Kata
- **Date:** Monday, 29 June 2026, 6:00–8:30 PM
- **Venue:** Vonage office, Shoreditch, London
- **Cost:** Free · **Status:** Full — waitlist open
- **RSVP:** https://luma.com/cccl.lon9
- **Prerequisites:** Claude Code (installed & authenticated), GitHub account, git, gh CLI, VS Code

## Current status

| Kata | Name | Status |
|------|------|--------|
| 01 | Combine two markdown files | ✅ Done |
| 02 | Announcement from web | ✅ Done |
| 03 | Announcement infographic | ✅ Done |
| 04 | Three infographics in parallel | ✅ Done |
| 05 | Save your work with git | ✅ Done |
| 06 | Export to Word, PDF & Excel | ✅ Done |
| 07 | Give Claude a memory with CLAUDE.md | ✅ Done |
