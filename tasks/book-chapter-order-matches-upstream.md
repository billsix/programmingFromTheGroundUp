# The book's chapters and appendices in upstream's order

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21,
on branch `sphinx-port-review-2026-12-21`)

**Priority:** 3

**Difficulty:** 2

**Created:** 2026-12-21 (William Emerison Six <billsix@gmail.com>)

**Source:** `tasks/sphinx-port-review.md`, finding 1.

## BLUF

`docs/source/index.rst` lists the chapters in the order the 2025-08 pandoc conversion
left them: "Reading and Writing Simple Records" is 13th (upstream chapter 6, and
"Developing Robust Programs" builds on its programs), "Intermediate Memory Topics" comes
before "Sharing Functions with Code Libraries" (upstream 9 after 8), the appendices are
mixed in after the chapters in another order, and two pages that are not in the
upstream book (`cch.rst` from `CCh.xml`, a draft chapter the master document never
includes, and the empty `guidelines.rst`) are in the table of contents. Done means the
chapters run 1 to 13 and the appendices A to I as in
`upstreamSource/ProgrammingGroundUp.xml` and the upstream PDF, the PDF prints the
appendices as appendices (lettered), and the two extra pages are out of the table of
contents.

## Context

- Upstream order (`upstreamSource/ProgrammingGroundUp.xml`, the `<book>` body; the PDF's
  table of contents agrees): intro, memory, firstprog, functions, files, records,
  robust, linking, memoryint, counting, otherlang, optimization, wherenext; appendices
  guiap (A), instructionsap (B), syscallap (C), asciiap (D), ctranslationap (E), gdbap
  (F), historyap (G), fdlap (H), dedicationap (I).
- History: `9af4540` (pandoc) wrote the order; `de8caf9` only moved `fdlap.rst`;
  `78fc133` added the appendices ported later. No commit chose the chapter order.
- The upstream legal notice refers to the licence as "Appendix H".

## Plan

1. `index.rst`: chapters in upstream order, numbered (`:numbered:`).
2. Appendices: a second toctree, HTML only, and `latex_appendices` in `conf.py` so the
   PDF letters them A to I.
3. `cch.rst` and `guidelines.rst` get `:orphan:` and leave the table of contents, with a
   comment saying why.
4. Build HTML and PDF; check the table of contents of each.
