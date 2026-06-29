# 01. Combine two markdown files into a third

Practice having Claude Code **read from files and write a new one** — pulling facts from one
file, rules from another, and producing a finished document.

**Difficulty:** 🟢 Beginner · **Time:** ~15 min · **Concepts:** reading files, writing files

## Goal

End up with a new file, `announcement.md`, that turns the raw `event-details.md` into a polished
public announcement — written to the rules in `announcement-guidelines.md`. You never copy-paste
between files; Claude Code reads both and writes the result.

## Steps

1. Ask Claude to **read both** `event-details.md` and `announcement-guidelines.md` and tell you, in its own words, what each contains.
2. Ask it to **create `announcement.md`** — a public announcement built from the event details that follows every rule in the guidelines.
3. Read the result. Ask Claude to **check its own work** against the guidelines (word count, required details, no invented facts).
4. Iterate: change something in `event-details.md` (e.g. the venue), then ask Claude to **regenerate** `announcement.md`. Notice it picks up the change without you re-explaining anything.

## Success criteria

- [ ] `announcement.md` exists in this folder.
- [ ] It includes the date, time, venue, and RSVP link from `event-details.md`.
- [ ] It is under 150 words and has a single `#` title.
- [ ] It contains **no** details that aren't in `event-details.md`.
- [ ] After you edit `event-details.md`, a regenerated `announcement.md` reflects the change.

## Stretch goals

- Ask for **three different versions** of the hook line and pick your favourite.
- Ask Claude to also produce a `slack-post.md` — same content, formatted for Slack.
