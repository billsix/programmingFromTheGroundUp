# Restore the book's front matter: title page, copyright and licence notice

**Completed:** 2026-12-21, on branch `sphinx-port-review-2026-12-21` (go-ahead William
Emerison Six <billsix@gmail.com>, 2026-12-21).

**Source:** `tasks/sphinx-port-review.md`, finding 3.

The port had none of upstream's `<bookinfo>`: no editor, no copyright line, no licence
notice, no "not a reference book" notice; `docs/source/conf.py` said
`copyright = '2025, Jonathan Bartlett'`. The GFDL (section 4) requires a modified
version to preserve the document's copyright notices and its licence notice.

## What was done

- `docs/source/index.rst`, before the table of contents: author and editor, "Copyright
  © 2004 by Jonathan Bartlett" (the XML's year; the 1.0 PDF says 2003), the licence
  notice verbatim with its reference to the licence appendix as a `:ref:`, the
  trademark, purchase, "not a reference book" and electronic-copy paragraphs, in the
  order the 1.0 PDF prints them. A comment names the source.
- Left out, as the 1.0 PDF leaves them out: the print edition's ISBN, publisher and
  cataloging data (upstream marks them "not actual legal notices").
- Not added: the "Programming is a tool" paragraph the review planned for; it is
  commented out upstream ("This could be used elsewhere"), so it is not in the book.
- `conf.py`: `copyright = '2004, Jonathan Bartlett'` (the HTML footer and the PDF).

## The edition's own notice

GFDL section 4 also asks a modified version to add a copyright notice for the
modifications and to record them in the History section. The maintainer asked for both
(William Emerison Six <billsix@gmail.com>, 2026-12-21); they were added in the review's
second pass (`tasks/archive/2026/12/21/sphinx-port-review.md`).

## Verification

HTML and PDF build with no warning. In the PDF the notices come after the table of
contents (Sphinx places the root document's text there), not before it as in upstream's
PDF.
