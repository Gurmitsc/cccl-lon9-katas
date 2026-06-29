# 02. Write an announcement from a web page

Same job as Kata 01 — turn details into a polished announcement — but this time the details live
on the **web**. Claude Code fetches the page itself; you never copy-paste from the browser.

**Difficulty:** 🟢 Beginner · **Time:** ~15 min · **Concepts:** fetching web pages, writing files

## Goal

End up with a new file, `announcement.md`, built from a **live event page** and written to the
rules in `announcement-guidelines.md`. The difference from Kata 01: there's no local details
file — the source is a URL.

## Setup

This kata ships with one file — the rules (`announcement-guidelines.md`).

The event details live here (the source of truth) — a plain web page that fetches cleanly:

    https://raw.githubusercontent.com/cccl-ai/cccl-lon9/main/README.md

There's also a structured version at `…/main/event.json` if you'd rather Claude pull from JSON.

## Steps

1. Ask Claude to **fetch** `https://raw.githubusercontent.com/cccl-ai/cccl-lon9/main/README.md` and tell you, in its own words, what the event is — date, time, venue, and how to register. (Claude may ask permission to access the web the first time; allow it.)
2. Ask it to **read** `announcement-guidelines.md`.
3. Ask it to **create `announcement.md`** — built from the fetched page, following every rule in the guidelines.
4. Read the result. Ask Claude to **check its own work** against the guidelines (word count, required details, no invented facts).
5. Iterate: ask for a different hook, or a Slack-formatted version.

## Success criteria

- [ ] `announcement.md` exists in this folder.
- [ ] It includes the date, time, venue, and registration/RSVP link **as shown on the page**.
- [ ] It is under 150 words and has a single `#` title.
- [ ] It contains **no** details that aren't on the event page.
- [ ] If the page says the event is full / waitlist-only, the announcement reflects that.

## Stretch goals

- Point Claude at a **different** event URL and regenerate — same workflow, new source.
- Ask for both a webpage version and a `slack-post.md` from the same fetch.
