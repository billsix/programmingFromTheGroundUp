# Put a box beside each outdated statement in the book

**Completed:** 2026-12-23, on branch `out-of-date-boxes-and-errors`

**Created:** 2026-12-23 (William Emerison Six <billsix@gmail.com>)

The book dates from 2004. The research found 34 places where it is no longer true, and
the maintainer approved a box for each. The evidence is in
`tasks/reference/outdated-statements-evidence.md`.

- **40 boxes** are in 15 chapters: one for each item, a second short one where the same
  claim is made in another chapter (items 6 and 8), and four that point to another box
  or explain a corrected command. The original words stay.
- **Commands corrected:** `as --32 alloc.s`, `gcc -m32 -S file.c`, and `-g` in place of
  `--gstabs` in the GDB appendix, each with a short box.
- "About This Edition", in the first chapter, says what the boxes are; the document
  history has an entry.
- The boxes were put in by a script that read the approved words from this task
  (`tasks/adhoc/box-the-outdated-statements/add_boxes.py`, in the history).

**Carried over to github.com/billsix/spimulator `pgu/`**, branch
`pgu-out-of-date-boxes`: items 1, 2, 6 (short), 20, 21, 22, 24, 25 and 31, and the
cross-reference from the memory chapter. The box for item 2 leaves out its sentence
about Intel and AMD processors. Left out: item 8, since that copy speaks of 32-bit MIPS,
for which it is right; item 32, since the command there is meant to give native code;
and the rest, whose passages are not in that copy.

**Checked:** every address in a box answered on the day, except Intel's page, which
refuses automated requests. In the container: the GTK 4 command of item 27 (with
`gtk4-devel` installed for the test), `gcc -m32 -S`, the GDB and LLDB sessions with
`-g`, and two `stepi` after `break factorial`. HTML, PDF and EPUB build in both
repositories, with every box in each.
