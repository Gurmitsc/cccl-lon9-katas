# 07. Give Claude a memory with CLAUDE.md

Create a `CLAUDE.md` file in your project root and watch Claude Code read it automatically at the
start of every session — no re-explaining, no copy-pasting context, no "as I mentioned before".

**Difficulty:** 🟢 Beginner · **Time:** ~15 min · **Concepts:** `CLAUDE.md`, persistent project instructions, context without prompting

## What is CLAUDE.md?

`CLAUDE.md` is a plain markdown file you put at the root of a project. Claude Code reads it
automatically every time you start a session in that folder. It becomes Claude's standing
instructions — the things you'd otherwise repeat every conversation.

Put anything in it that you'd say at the start of every chat:
- What the project is and who it's for
- Rules Claude must follow (tools to use, files to avoid, tone)
- Shortcuts or domain knowledge Claude wouldn't otherwise have

## Goal

End up with a `CLAUDE.md` in the root of this repo that makes Claude genuinely useful for this
workshop — so that in a fresh session, Claude already knows the project without being told.

## Steps

1. Ask Claude: **"What context do you wish you had about this project?"** — it will tell you what
   it has to re-infer every session.
2. Ask it to **create a `CLAUDE.md`** at the project root capturing that context:
   - What this repo is and what the katas teach
   - The folder structure and naming convention (`katas/NN-name/`)
   - Any rules (e.g. "never run git push without asking", "keep HTML self-contained")
   - Useful facts (stack: Python via uv, gh CLI at `/c/Program Files/GitHub CLI/gh.exe`)
3. **Read it yourself** — remove anything wrong or too verbose.
4. **Start a fresh Claude Code session** in this folder and ask something project-specific
   *without* giving any context. See if Claude answers correctly from `CLAUDE.md` alone.

## Success criteria

- [ ] `CLAUDE.md` exists at the project root.
- [ ] It describes the project, folder structure, and at least two standing rules.
- [ ] In a **fresh session**, Claude answers a project-specific question correctly without being told the context.
- [ ] The file is under 200 lines — concise enough that Claude reads all of it.

## Stretch goals

- Add a **"current status" section** that you update after each kata (Claude can update it too).
- Create a **sub-project `CLAUDE.md`** inside one kata folder with rules specific to that kata.
- Ask Claude to **critique its own `CLAUDE.md`** — is anything missing or redundant?
