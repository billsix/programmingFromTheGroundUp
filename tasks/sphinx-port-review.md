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
  (`3319dab`).
- Cross-references, footnotes, emphasis, tables and the five figures match upstream per
  chapter. Upstream's figures have no captions; its floating-point table is commented
  out upstream.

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
