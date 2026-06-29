# 03. Turn the announcement into an infographic

Take the plain-text announcement and have Claude Code turn it into a **polished, self-contained
HTML poster** — a one-page event flyer you open in your browser.

**Difficulty:** 🟡 Intermediate · **Time:** ~15 min · **Concepts:** generating HTML/CSS, the edit → open-in-browser → refine loop

## Goal

End up with `announcement.html` — a single self-contained file (no internet needed) that presents
the event as a good-looking poster. You start from `announcement.md` and never touch the HTML by hand.

## Steps

1. Ask Claude to **read `announcement.md`**.
2. Ask it to **create `announcement.html`** — one self-contained file (inline CSS, no external links or CDNs) styled as a poster.
3. **Open it** in your browser: `open announcement.html`.
4. **Refine in a loop** — ask for changes ("make it warmer", "add the run of show as a timeline", "use a teal and orange scheme") and re-open after each.
5. Ask Claude to **double-check it's self-contained** (no `http://`/`https://` asset or font links) so it works offline.

## Success criteria

- [ ] `announcement.html` exists, and opening it shows a styled **poster**, not plain text.
- [ ] It includes the event title, date, time, venue, and RSVP link.
- [ ] It is **one self-contained file** — renders offline (no external CSS/JS/font/image URLs).
- [ ] All facts match `announcement.md` — nothing invented.

## Stretch goals

- Add a **run-of-show timeline** and a **"what to bring" checklist** as distinct sections.
- Ask for a **dark mode** or a **print-friendly** one-page layout.
