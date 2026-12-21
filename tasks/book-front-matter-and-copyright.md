# Restore the book's front matter: title page, copyright and licence notice, preface

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21,
on branch `sphinx-port-review-2026-12-21`)

**Priority:** 2

**Difficulty:** 2

**Created:** 2026-12-21 (William Emerison Six <billsix@gmail.com>)

**Source:** `tasks/sphinx-port-review.md`, finding 3.

## BLUF

The port has none of upstream's `<bookinfo>` or its opening paragraph: no editor
("Edited by Dominick Bruno, Jr."), no copyright line, no licence notice (GFDL 1.1 or
later, no invariant sections, plus the grant of full rights to the code examples), no
"This book is not a reference book" notice, and no preface ("Programming is a tool.").
`docs/source/conf.py` says `copyright = '2025, Jonathan Bartlett'`, a year upstream
never used. The GFDL (section 4) requires a modified version to preserve the
document's copyright notices and the licence notice, so this is a licence matter as
well as fidelity. Done means the built book opens with upstream's title-page facts,
notice and preface, and every page's copyright line names the right years.

## Context

- `upstreamSource/ProgrammingGroundUp.xml`, `<bookinfo>` (author, editor, `<copyright>`
  2004, `<legalnotice>`) and the paragraph after it.
- The PDF (version 1.0) prints "Copyright © 2003 by Jonathan Bartlett"; the XML (1.1)
  says 2004; the chapter files' comments say 2002.
- GFDL 1.3 section 4 (Modifications): preserve all copyright notices, add one for the
  modifications, preserve the licence notice. The book's copyright line therefore
  names Jonathan Bartlett for the original; the maintainer's modifications are
  credited by a line of their own.

## Plan

1. `conf.py`: `copyright = '2002-2004, Jonathan Bartlett'`; the editor in the LaTeX
   title page (`latex_documents` author field).
2. A front-matter page first in the toctree (`frontmatter.rst`): editor, the copyright
   line, the legal notice paragraphs verbatim (the licence appendix referred to by
   `:ref:`), the "not a reference book" paragraph, and the preface paragraph. A
   sentence noting this edition's modifications (the port to Sphinx and the changes
   listed in `docs/PORTING_QA.md`) and who made them.
3. Build; check the HTML first page and the PDF's opening pages.
