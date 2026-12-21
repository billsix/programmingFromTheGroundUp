# The book's chapters and appendices in upstream's order

**Completed:** 2026-12-21, on branch `sphinx-port-review-2026-12-21` (go-ahead William
Emerison Six <billsix@gmail.com>, 2026-12-21).

**Source:** `tasks/sphinx-port-review.md`, finding 1.

`docs/source/index.rst` listed the chapters in the order the 2025-08 pandoc conversion
(`9af4540`) left them: "Reading and Writing Simple Records" 13th instead of 6th
("Developing Robust Programs" builds on its programs), "Intermediate Memory Topics"
before "Sharing Functions with Code Libraries", the appendices after the chapters in
another order and numbered as chapters, and two pages that are not in the upstream book
in the table of contents. No commit had chosen that order (`de8caf9` only moved
`fdlap.rst`).

## What was done

- `index.rst`: the thirteen chapters in upstream's order
  (`upstreamSource/ProgrammingGroundUp.xml`, matching the upstream PDF), `:numbered:`;
  the nine appendices (GUI, instructions, system calls, ASCII, C translation, GDB,
  history, licence, dedication) in a second, HTML-only toctree.
- `conf.py`: `latex_appendices` lists the same nine, so the PDF letters them A to I as
  upstream does (the licence is Appendix H, which the upstream legal notice names).
- `cch.rst` (`upstreamSource/CCh.xml`, a draft chapter the master document never
  includes) and `guidelines.rst` (an empty upstream stub) are `:orphan:` with a comment
  saying why, and out of the table of contents. The files stay.

## Verification

Built in the project image (`tasks/adhoc/sphinx-port-review/build_check.sh`; the
`docs/Makefile` targets run an interactive aspell pass first): HTML and LaTeX builds
with no warning; the PDF's table of contents reads chapters 1 to 13 and appendices A to
I in upstream's order, with no unresolved reference (`??`) in its text.
