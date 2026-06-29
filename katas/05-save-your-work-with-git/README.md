# 05. Save your work with git (without the fear)

Let Claude Code **save your work with git** — and, if you're ready, publish it to GitHub. You never
memorise a git command; you ask in plain English and Claude runs it (and shows you what it ran).

**Difficulty:** 🟡 Intermediate · **Time:** ~15 min · **Concepts:** git (`init` / `add` / `commit` / `log`) · **Stretch:** the `gh` CLI

## Setup

⚠️ **Work in a fresh folder OUTSIDE this workshop repo.** A git repo inside another gets confusing
fast. Start Claude Code from your home directory: `cd ~` then `claude`. You don't need any starter
files — Claude will create the project.

## Steps

1. Ask Claude to **create a new project folder** outside this repo — e.g. `~/cccl-git-kata` — with one simple file in it.
2. Ask it to **turn that folder into a git repository and make the first commit** — `git init`, `git add`, `git commit` with a clear message. Ask it to **show you the commands** it runs.
3. Ask Claude to **make a small change**, then **commit again** with a message that describes the change.
4. Ask Claude to **show the history**: `git log --oneline`. You should see your two commits.
5. **(Stretch — needs GitHub)** Ask Claude to **publish it to GitHub** with the `gh` CLI: create a repo and push. Then make a branch, change a file, and have it **open a pull request**.

## Success criteria

- [ ] A new project folder exists **outside** this workshop repo, with at least one file.
- [ ] It's a git repository with **at least two commits** and clear, sensible messages.
- [ ] You can see both commits with `git log --oneline`.
- [ ] You saw the actual git commands Claude ran — you didn't just trust it.
- [ ] **(Stretch)** the repo is live on GitHub and you can open its URL.
