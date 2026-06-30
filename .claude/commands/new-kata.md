Scaffold a new kata folder from $ARGUMENTS.

$ARGUMENTS should be in the format: `<number> <name>` — e.g. `10 my-kata-name`.

Steps:
1. Parse $ARGUMENTS: the first token is the two-digit number, the rest is the kebab-case name.
2. Create the folder `katas/<number>-<name>/`.
3. Create `katas/<number>-<name>/README.md` with this template:

---
# <number>. <Title from name, spaces instead of hyphens, title case>

Brief description of what this kata teaches.

**Difficulty:** 🟡 Intermediate · **Time:** ~15 min · **Concepts:** TBD

## Goal

Describe the end state.

## Steps

1. Step one.
2. Step two.
3. Step three.

## Success criteria

- [ ] Criterion one.
- [ ] Criterion two.

## Stretch goals

- Stretch goal one.
---

4. Tell me the path created and remind me to fill in the description, steps, and criteria.
