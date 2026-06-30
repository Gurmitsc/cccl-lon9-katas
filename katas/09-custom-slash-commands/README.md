# 09. Build your own slash commands

Turn your most-used prompts into **one-word slash commands** that work in every session.
`/status`, `/publish`, `/review` — you define them, Claude runs them.

**Difficulty:** 🟡 Intermediate · **Time:** ~15 min · **Concepts:** custom slash commands, `.claude/commands/`, reusable prompts

## What are custom slash commands?

Claude Code looks for markdown files in `.claude/commands/` at your project root. Each file becomes
a slash command named after the file:

```
.claude/commands/status.md   →   /status
.claude/commands/publish.md  →   /publish
```

When you type `/status`, Claude reads the file and executes it as a prompt — every time, reliably,
without you typing it out. You can include arguments with `$ARGUMENTS`.

## Goal

Create three slash commands that are genuinely useful for this workshop repo, then run each one.

## Steps

1. Create `.claude/commands/status.md` — a command that checks the current state of the repo:
   git status, which katas are complete, and what's uncommitted.

2. Create `.claude/commands/publish.md` — a command that stages all changes, writes a commit
   message, commits, and pushes to GitHub (with a confirmation step).

3. Create `.claude/commands/new-kata.md` — a command that scaffolds a new kata folder. Use
   `$ARGUMENTS` for the kata number and name:

   > `/new-kata 10 my-kata-name`

4. **Run each command** to verify it works:
   - Type `/status` — does Claude summarise the repo state?
   - Type `/publish` — does it stage, commit (with a sensible message), and push?
   - Type `/new-kata 10 test-kata` — does it create `katas/10-test-kata/README.md`?

5. Clean up: delete `katas/10-test-kata/` after testing `/new-kata`.

## Success criteria

- [ ] `.claude/commands/status.md` exists and `/status` runs without extra prompting.
- [ ] `.claude/commands/publish.md` exists and `/publish` commits and pushes.
- [ ] `.claude/commands/new-kata.md` exists and `/new-kata 10 test-kata` creates the folder.
- [ ] You typed a slash command and saw Claude act on it immediately.

## Stretch goals

- Add a `/review` command that checks all kata `announcement.html` files are self-contained
  (no external URLs) and reports any that aren't.
- Add `$ARGUMENTS` to `/publish` so you can pass a custom commit message:
  `/publish fix typo in kata 03 README`
