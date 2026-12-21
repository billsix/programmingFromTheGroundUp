# Review the Sphinx port against the upstream source and PDF

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21,
on branch `sphinx-port-review-2026-12-21`)

**Priority:** 3

**Difficulty:** 5

**Created:** 2026-12-21 (William Emerison Six <billsix@gmail.com>)

## BLUF

Compare the book as this repository builds it (`docs/source/*.rst`, the code in `src/`,
and the HTML and PDF built from them) with the upstream DocBook XML and code
(`upstreamSource/`) and the upstream PDF (`upstreamSource/ProgrammingGroundUp-1-0-booksize.pdf`,
which cannot be rebuilt: the DocBook toolchain is too old). Use the git history to sort
each difference into intentional (the maintainer's changes) or a port problem. Each
real problem gets its own task, done on this branch; the same review is then done for
the MIPS port of the book in github.com/billsix/spimulator (`pgu/`).

## Context

- `docs/PORTING_QA.md` and `tasks/archive/2026/05/24/SESSION_NOTES.md`: the earlier
  review (May 2026), what it fixed and what it left open (GFDL quotes, the Inkscape
  command typo, upstream typos kept on purpose).
- `CLAUDE.md` "Conventions": the book text is faithful to upstream; upstream typos are a
  fidelity-vs-polish call.
- The upstream XML is version 1.1 (2004-04-18, `upstreamSource/HistoryAp.xml`); the
  PDF is version 1.0 (2004-01-31). Where the PDF and the port differ, the XML decides
  which version the port follows: a difference that is in the XML is an upstream
  revision, not a port bug.

## Plan

1. Code: diff each `src/` file against its `upstreamSource/` copy; check each
   `literalinclude` against the program the XML includes at the same place.
2. Text: compare each chapter's words between the XML and the reStructuredText
   (`tasks/adhoc/sphinx-port-review/`), and read the differences against the git
   history.
3. Build the HTML and PDF in the project image; read the build warnings and check the
   rendered output (code listings, figures, tables, cross-references) against the
   upstream PDF.
4. A task per real problem; do each; archive.
5. The same for `pgu/` in spimulator.

## Findings

(filled in as the review goes)
