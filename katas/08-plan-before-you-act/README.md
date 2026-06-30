# 08. Plan before you act

Make Claude Code **show its plan before touching anything** — then approve, edit, or reject it.
Plan mode is the difference between "Claude did something unexpected" and "I reviewed it first".

**Difficulty:** 🟡 Intermediate · **Time:** ~15 min · **Concepts:** plan mode, reviewing before executing, safe iteration

## What is plan mode?

Plan mode is a Claude Code setting where Claude **writes out every action it intends to take**
before taking any of them — and waits for your go-ahead. Nothing is created, edited, or deleted
until you approve.

Turn it on two ways:
- Press **Shift + Tab** to toggle it on/off mid-conversation
- Type `/plan` as your first message in a session

You'll see Claude describe each step ("I will read X", "I will create Y", "I will run Z") and then
pause. You can say "go ahead", edit the plan, or cancel entirely.

## Goal

Use plan mode to safely reorganise this project — adding a top-level `README` update and a
`CHANGELOG.md` — reviewing Claude's plan before a single file is touched.

## Steps

1. **Enter plan mode** — press `Shift + Tab` (you'll see a plan mode indicator appear).
2. Ask Claude: **"Update the root README.md to add kata 08 to the table, and create a
   `CHANGELOG.md` that lists all katas completed so far with one line each."**
3. **Read the plan** Claude proposes. Check:
   - Does it list the right files?
   - Does it plan to touch anything it shouldn't?
   - Is the order sensible?
4. **Approve it** — say "go ahead" (or just press Enter if prompted).
5. Open the files to confirm they look right.
6. **Toggle plan mode off** (Shift + Tab again) and make one small tweak without planning — notice
   the difference in how Claude responds.

## Success criteria

- [ ] You entered plan mode **before** giving Claude the task.
- [ ] You **read and approved** the plan before any file was changed.
- [ ] `CHANGELOG.md` exists and lists katas 01–08.
- [ ] `README.md` at the root includes kata 08 in the table.
- [ ] You experienced the difference between planned and unplanned execution.

## Stretch goals

- Give Claude a **deliberately risky task** (e.g. "delete all `.html` files in variants/") in plan
  mode and **reject the plan** — practice saying no before anything is lost.
- Ask Claude to plan a **multi-step refactor** across several files and edit the plan before
  approving (change the order, remove a step).
