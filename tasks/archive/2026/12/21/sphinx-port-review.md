# Review the Sphinx port against the upstream source and PDF

**Completed:** 2026-12-21, on branch `sphinx-port-review-2026-12-21` (go-ahead William
Emerison Six <billsix@gmail.com>, 2026-12-21).

The book as this repository builds it (`docs/source/*.rst`, `src/`, and the HTML and
PDF) was compared with the upstream DocBook XML and code (`upstreamSource/`) and the
upstream 1.0 PDF, which cannot be rebuilt. The XML is version 1.1 (2004-04-18), the PDF
1.0 (2004-01-31); where they differ the XML decided. Each difference was read against
the git history to sort intentional changes from port problems.

## What was intentional (left alone)

- Code: every `src/*.s` is byte-identical to `upstreamSource/`. `Hello-World.c`
  (formatting, `<stdio.h>`), `Hello-World.py` (Python 3 `print`, `379177e`) and
  `gnome-example-c.c` (GTK4, `c6db7d3`) differ on purpose. Each chapter's
  `literalinclude` shows the program the XML includes at the same place.
- Text: `--32`/`-32` and `-m elf_i386` on the build commands (`1bf04b6`, `d27fb80`);
  upstream typos fixed (`3b2a6da`); the Phase 8 code fixes in the prose (`329ce79`:
  `$500`, `ST_INPUT_DESCRIPTOR`, `SYS_BRK`, `$helloworld`, the Intel-syntax example, the
  C-translation offsets and `&a`); line numbers on the listings (`:lineno-match:` and
  `:linenos:`) and `:language: asm` (`ee64012`); the LLDB section in the GDB appendix
  (`78fc133`).
- Cross-references, footnotes and table titles match upstream per chapter; its
  floating-point table is commented out upstream. (The first pass also said upstream's
  figures have no captions. That was wrong: see "Second pass".)

## Port problems found and fixed

1. Chapter and appendix order left by the pandoc conversion:
   `tasks/archive/2026/12/21/book-chapter-order-matches-upstream.md`.
2. Six titled notes and warnings and one example lost their titles:
   `tasks/archive/2026/12/21/book-admonition-and-example-titles.md`.
3. Front matter, copyright and licence notice missing (`conf.py` said 2025):
   `tasks/archive/2026/12/21/book-front-matter-and-copyright.md`.
4. All 775 index entries lost: `tasks/archive/2026/12/21/book-restore-index-entries.md`.
5. A stray `inkscape` line in `docs/Makefile`:
   `tasks/archive/2026/12/21/docs-makefile-stray-inkscape-line.md`.

The same review of the MIPS port (`pgu/` in github.com/billsix/spimulator) is that
repository's `tasks/archive/2026/12/21/pgu-port-review.md`.

## How it was checked

- `tasks/adhoc/sphinx-port-review/word_diff.py` compared each chapter's words, XML
  against reStructuredText (deleted with this archive). What it reported that is not a
  problem: table text (the script skipped table bodies), and the build-flag insertions.
- `tasks/adhoc/sphinx-port-review/build_check.sh` built the HTML and PDF in the project
  image with `podman run --rm`, not `make html`/`make pdf`: those run an interactive
  aspell pass first, and the repository has no `shell-exec` target. Final build: no
  warning, no unresolved reference.

## Second pass: everything the reader sees

The maintainer asked whether the tables and formatting were really checked
(William Emerison Six <billsix@gmail.com>, 2026-12-21). They were not: `word_diff.py`
skipped table bodies and code, and the first pass compared counts. A second script,
`tasks/adhoc/sphinx-port-review/compare_rendered.py` (deleted with its commit), compared
each page of the built HTML, all text included, with the XML (code entities expanded),
and compared the phrases upstream sets in italics or as code with the page's. What was
left after the intentional changes above, Sphinx's typographic quotes and dashes, and
cross-reference text, was fixed:

- **Figure captions:** all five figures had lost upstream's caption (they were
  substitution images). They are `figure`s with the caption in italics.
- **ASCII table:** the `+` and `-` cells were empty (read as list markers), `&` and `'`
  shared one cell leaving the `+7` cell empty, and `"` and `'` came out as curly quotes.
- **Book titles:** 45 `<citetitle>`s (the reading lists in "Moving On from Here", and
  one each in "Dealing with Files", "All About Functions" and the instructions
  appendix) had lost their italics.
- **A footnote** in "Your First Programs" printed its code markup literally
  ("letter ``e``?").
- **The GDB quick-reference** had lost its title, "Common GDB Debugging Commands" (a
  rubric above its tables).
- **Wording:** the `lseek` row said "Reposition" (from `78fc133`; upstream
  "Repositions"), and the licence's addendum template had lost its "©".

The table cells of the instruction, system-call and GDB appendices matched upstream
word for word.

## This edition's copyright line and history entry

The maintainer asked for them (2026-12-21; the GFDL, section 4, asks a modified version
for both): `docs/source/index.rst` has "Copyright © 2025, 2026 by William Emerison Six
(Sphinx edition)" after the original's line, `conf.py` both, and
`docs/source/historyap.rst` an entry listing the edition's changes.
