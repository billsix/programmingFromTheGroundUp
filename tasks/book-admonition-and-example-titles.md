# Restore the titles of the book's notes, warnings and example

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21,
on branch `sphinx-port-review-2026-12-21`)

**Priority:** 4

**Difficulty:** 1

**Created:** 2026-12-21 (William Emerison Six <billsix@gmail.com>)

**Source:** `tasks/sphinx-port-review.md`, finding 2.

## BLUF

The conversion turned each titled `<note>`/`<warning>` into a plain `.. note::` or
`.. warning::`, so the box says "Note" where upstream says "Quick System Call Review",
and the one `<example>` lost its title ("Example 1-1. How the computer processes
keyboard sigals" in the PDF). Done means the six titled boxes and the example carry
upstream's titles.

## Context

The titled elements (`upstreamSource/*.xml`): FirstProgsCh "Quick System Call Review"
(note), FunctionsCh "Destruction of Registers" (warning) and "Extended Specification"
(note), LinkingCh "Compatibility Note" (note), MemoryIntCh "Resident Set Size" (note),
IntroductionCh "How the computer processes keyboard sigals" (example; "sigals" is
upstream's typo, kept per `CLAUDE.md` "Conventions"... but the maintainer's spelling
sweep `3b2a6da` fixed upstream typos elsewhere, so it is fixed here too). The GDBAp
warning has no title.

## Plan

1. Each titled note/warning becomes `.. admonition:: TITLE` with `:class: note` or
   `:class: warning`.
2. The example's literal block becomes a `code-block` with `:caption:`.
3. Build; check each in HTML and PDF.
