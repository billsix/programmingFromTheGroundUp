# Correct nine plain errors in the book

**Status:** ready; approved by William Emerison Six <billsix@gmail.com>, 2026-12-23,
work not started

**Priority:** 4

**Difficulty:** 3

**Created:** 2026-12-23

## BLUF

The research for `tasks/box-the-outdated-statements.md` found nine statements that were
wrong when they were written, not outdated since. Done means each is corrected, the book
builds, and the ones that also occur in spimulator's copy are corrected there.

## Context (read first)

- `CLAUDE.md`, "Conventions": what may change in the original text.
- "Tested" means tried in this project's container on 2026-12-23. The rest was read, not
  run: check each before correcting it.
- Several touch the same files as the boxes task. Do the two one after the other.

## The errors

- memoryint.rst: `brk` never returns 0 on failure. It returns the current break (tested,
  and stated in the manual page), so `alloc.s` cannot notice that memory has run out. It
  also does not round the break up to a page (tested).
- memoryint.rst: the instructions given as equal to `pushl` and `popl` are in the wrong
  order.
- firstprog.rst: `.int` is described as two storage locations; the assembler reserves
  four (tested).
- robust.rst: `jl continue_processing` tests the wrong way round; it should be `jge` or
  `jns`.
- ctranslationap.rst: in the while loop, `jge loop_end` after `cmpl %eax, %ebx` is the
  wrong way round for `a < b`; it should be `jle`.
- linking.rst: `objdump -R` lists relocations, not the symbols a library defines;
  `objdump -T` does that (tested).
- gdbap.rst: `print/$eax` prints decimal (tested); hexadecimal is `print/x $eax`.
- gdbap.rst, LLDB table (newer text): `breakpoint set --line` *linenum* fails before the
  program has run. It needs `--file maximum.s` as well (tested).
- instructionsap.rst: volume 1 of the Intel manual is "Basic Architecture", not "System
  Programming Guide"; and `mov`, `lea`, `push` and `jmp` do not affect the flags.

## Plan

1. Check each error against the text and, where it can be run, in the container.
2. Correct it. Where a program changes (`alloc.s`, the `robust.rst` example), change the
   source under `src/` and the prose about it together, and run the program.
3. `make html`, `make pdf` and `make epub`.
4. Look for each one in github.com/billsix/spimulator `pgu/docs/source/`, a fork of this
   book rewritten for MIPS, and correct it there where it applies. Most are about x86
   and probably do not.

## Open question

1. Should a correction be marked in the text, as the outdated statements are, or made
   silently with a list near the front of the book? Recommended: the list, so that the
   chapters stay easy to read.
