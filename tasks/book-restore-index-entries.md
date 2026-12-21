# Restore the book's index (775 index entries lost in the conversion)

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21,
on branch `sphinx-port-review-2026-12-21`)

**Priority:** 4

**Difficulty:** 5

**Created:** 2026-12-21 (William Emerison Six <billsix@gmail.com>)

**Source:** `tasks/sphinx-port-review.md`, finding 4.

## BLUF

Upstream marks 775 index terms (`<indexterm>` in the chapter and appendix XML); version
1.0's history entry says "Added full index", and the PDF ends with it. The conversion
dropped every one, so the Sphinx book has no index (the HTML `genindex` page and the
PDF index are empty). Done means each upstream index term is a `.. index::` entry
placed before the paragraph that holds it, and the HTML and PDF indexes list them.

## Context

- An `<indexterm>` has a `<primary>` and optionally a `<secondary>`; some hold
  `<literal>` or entity text (`FIXMEAMPeax;` is `%eax`).
- Sphinx: `.. index:: single: primary; secondary` before a paragraph, at the
  paragraph's indentation; an index entry cannot sit inside a literal block or a table
  row, so a term there goes before the block.
- The word-level alignment in `tasks/adhoc/sphinx-port-review/word_diff.py` maps an
  upstream word to the port's word, so each term's paragraph can be found
  mechanically.

## Plan

1. `tasks/adhoc/book-restore-index-entries/insert_index.py`: for each chapter, align
   the XML and reStructuredText words; for each index term, find the port line of the
   aligned word, walk up to the start of its top-level block, and insert the entries
   there (several terms of one block in one directive). Idempotent: it does nothing to
   a block that already has its entries.
2. Read the diff for a sample of chapters; build; check that the build adds no warning
   and the index pages list the terms.
