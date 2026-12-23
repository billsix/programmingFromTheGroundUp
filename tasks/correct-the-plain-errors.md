# Correct nine plain errors in the book

**Completed:** 2026-12-23, on branch `out-of-date-boxes-and-errors`

**Created:** 2026-12-23 (William Emerison Six <billsix@gmail.com>)

Nine statements were wrong when they were written. They are corrected in the text with
no mark there, and listed in "About This Edition" in the first chapter, as William
Emerison Six <billsix@gmail.com> decided on 2026-12-23.

- **`brk`:** on failure Linux returns the old break, never 0, and it does not round up.
  `src/alloc.s` compared the result with 0, so it handed out memory that it did not
  have; it now compares it with the break it asked for. `src/c/alloc.c` had the same
  fault and the same fix.
- `pushl` lowers %esp before it stores. `.int` is four bytes (`.short` is two). The test
  after `open` in the robust-programs chapter is `jge`. The `while` loop ends with
  `jle`. A library's symbols are shown by `objdump -T`. Hexadecimal is `print/x $eax`.
  LLDB needs `--file` with `--line`. Volume 1 of the Intel manual is "Basic
  Architecture".
- The instruction tables no longer say that moves, `leal`, `pushl`, `popl`, `xchgl`,
  jumps, `call`, `ret` and `int` change the flags. The research named four of these; the
  others had the same mistake.
- One markup slip on the way: the first volume in the list of Intel manuals was set as
  code.

**Checked:** with memory limited, the old `alloc.s` reported success for 2,000 MB and
the new one returns 0; a small request works in both. `src/c/alloc.c` behaves the same
way, before and after. `.int` takes four bytes and `.short` two.

**spimulator's copy** has none of these errors: its loop and its test after `open` are
right, and the other passages are not in it.
