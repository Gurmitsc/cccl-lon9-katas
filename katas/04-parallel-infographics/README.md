# 04. Three infographics at once (parallel subagents)

Have Claude Code spawn **three subagents that work in parallel**, each designing a
differently-styled infographic from the same announcement — then compare them and pick a winner.
You stop *doing* and start *directing*.

**Difficulty:** 🔴 Advanced · **Time:** ~20 min · **Concepts:** subagents, parallel delegation, comparing options

> Builds on Kata 03. If you haven't done it, do that first.

## Goal

End up with three self-contained HTML posters in `variants/` — `a-minimal.html`, `b-bold.html`,
`c-corporate.html` — each visibly different, all built at the same time by separate agents. Then
choose the best, or have Claude merge the strongest bits into one final `announcement.html`.

## Steps

1. Ask Claude to **read `announcement.md`**.
2. Ask it to **spawn three subagents in parallel**. A prompt that works well:

   > Spawn three subagents in parallel. Each one designs a single self-contained HTML event poster from `announcement.md` — all CSS inline, no external assets, works offline. Give them different styles: (1) minimal / editorial, (2) bold / playful, (3) clean / corporate. Write them to `variants/a-minimal.html`, `variants/b-bold.html`, and `variants/c-corporate.html`.

3. Wait for all three to finish, then **open them**: `open variants/*.html`.
4. **Compare and decide** — ask Claude to pick the strongest and explain why, or to **merge** the best elements into a final `announcement.html`.

## Success criteria

- [ ] Three files exist: `variants/a-minimal.html`, `variants/b-bold.html`, `variants/c-corporate.html`.
- [ ] They were produced by **subagents running in parallel** — not one-by-one.
- [ ] Each is **self-contained** and includes the title, date, time, venue, and RSVP link.
- [ ] The three are **visibly different** in style.
- [ ] You picked a winner, or produced a merged final poster.

## Stretch goals

- Spawn a **fourth "judge" subagent** that ranks the three against a rubric and recommends one.
- Scale up: ask for **five** styles at once and see how parallel delegation holds up.
