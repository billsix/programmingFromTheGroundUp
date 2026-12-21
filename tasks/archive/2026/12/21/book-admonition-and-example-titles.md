# Restore the titles of the book's notes, warnings and example

**Completed:** 2026-12-21, on branch `sphinx-port-review-2026-12-21` (go-ahead William
Emerison Six <billsix@gmail.com>, 2026-12-21).

**Source:** `tasks/sphinx-port-review.md`, finding 2.

The conversion turned each titled `<note>`/`<warning>` into a plain `.. note::` or
`.. warning::`, so each box said "Note" where upstream says, for example, "Quick System
Call Review", and the one `<example>` lost its title.

## What was done

- `.. admonition:: TITLE` with `:class: note` or `:class: warning` (the same styling),
  carrying upstream's title: `firstprog.rst` "Quick System Call Review",
  `functions.rst` "Destruction of Registers" (warning) and "Extended Specification",
  `linking.rst` "Compatibility Note", `memoryint.rst` "Resident Set Size". The untitled
  warning in `gdbap.rst` stays as it was.
- `intro.rst`: the keyboard diagram is a `code-block` captioned "How the computer
  processes keyboard signals" (upstream: "sigals"; fixed in the spirit of the
  maintainer's spelling sweep `3b2a6da`).

## Verification

HTML and PDF build with no warning; the PDF shows each title on its box and "Listing 1:
How the computer processes keyboard signals" on the diagram.
