# Restore the book's index (775 index entries lost in the conversion)

**Completed:** 2026-12-21, on branch `sphinx-port-review-2026-12-21` (go-ahead William
Emerison Six <billsix@gmail.com>, 2026-12-21).

**Source:** `tasks/sphinx-port-review.md`, finding 4.

Upstream marks 775 index terms in the book's chapters and appendices (`<indexterm>`;
version 1.0's history entry says "Added full index", and the upstream PDF ends with it).
The conversion dropped every one, so the Sphinx book had no index.

## What was done

- `tasks/adhoc/book-restore-index-entries/insert_index.py` aligned each chapter's XML
  words (with a marker where each term stood; a term inside a footnote counts at the
  footnote's anchor) with the reStructuredText's words, line by line, and wrote the
  terms as `.. index::` entries (`single: primary; secondary`) at the start of the block
  that holds each one: the paragraph; the whole list or definition list, so no list is
  split; the table or code block's lead-in; a section's body after its title, so no
  label is separated from its heading. One directive per block; a file that already has
  an index entry is skipped, so a second run changed nothing.
- All 775 terms in the 19 chapters and appendices that have any, in 336 directives. The
  `zone` attribute of the appendix tables' terms (the whole table) became an entry
  before the table.
- Terms keep upstream's wording, including its spelling ("persistance").

## Verification

HTML and PDF build with no warning and no unresolved reference; `genindex.html` has 767
entry links (terms repeated within one block were merged) and the PDF ends with a
six-page index; no `.. index::` text leaked into a page. A first run split the "flags"
definition list in `instructionsap.rst` into six lists; the script was changed to treat
a definition list as one block and re-run on the original files.
