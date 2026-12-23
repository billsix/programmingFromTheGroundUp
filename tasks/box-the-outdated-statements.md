# Put a box beside each outdated statement in the book

**Status:** ready; all 34 items approved 2026-12-23, work not started

**Priority:** 4

**Difficulty:** 4

**Created:** 2026-12-23

## BLUF

The book dates from 2004, and some of what it says about computers is no longer true.
Leave the original words alone, and after each outdated statement add a box that says so
and gives the current facts. The research is done: 34 places, listed below with proposed
text and all approved. Done means that every item has its box, the book builds in HTML,
PDF and EPUB, and the boxes that apply are in spimulator's copy of the book too.
**Nothing in the book has been changed yet.**

## The list

Asked for by William Emerison Six <billsix@gmail.com>, 2026-12-23: do the research
first, and list everything for confirmation before any work on the book. The proposed
wording is under each number in "The list in full".

|  | File | Outdated statement | Importance |
| -- | -- | -- | -- |
| 1 | intro | mailing list's address moved | useful |
| 2 | intro | K-12 Linux Project is gone | useful |
| 3 | intro | beginner's guide and user-group links are dead | useful |
| 4 | intro | Red Hat 8.0; 64-bit distributions; ARM is the other processor now | required |
| 5 | intro | telnet, PuTTY address (wrong site), Knoppix; now ssh and WSL | required |
| 6 | memoryint | 16 to 512 MB of RAM; now 16 or 32 GB | required |
| 7 | firstprog | `--32` and `-m elf_i386` never explained; missing for `alloc.s` | required |
| 8 | firstprog | "64-bit processors are not widely used" | required |
| 9 | firstprog | `int $0x80` against `syscall`, and the call numbers | useful |
| 10 | functions | calling convention: 64-bit passes parameters in registers | required |
| 11 | functions | `%ebp` is "a lot faster" | useful |
| 12 | linking | `ldd` output; where 32-bit libraries live | required |
| 13 | linking | size of `long` and pointers | useful |
| 14 | linking | dynamic-linking links are dead | useful |
| 15 | memoryint | stack at 0xbfffffff; addresses are now random | required |
| 16 | memoryint | swap needs a partition | useful |
| 17 | memoryint | `top` column is RES, not RSS | minor |
| 18 | memoryint | `malloc` uses `mmap` too | useful |
| 19 | memoryint | memory links are dead | useful |
| 20 | counting | floating point is much slower | required |
| 21 | counting | byte-order link is dead | minor |
| 22 | optimization | compilers cannot inline across calls | required |
| 23 | optimization | speed of addressing modes; caches matter more | useful |
| 24 | optimization | several processors is unusual | required |
| 25 | wherenext | newer editions of the books | useful |
| 26 | wherenext | assembly websites (one now a stranger's site) | required |
| 27 | guiap | GNOME examples cannot be built | required |
| 28 | guiap | Glade and Borland | useful |
| 29 | instructionsap | Intel and GNU manual links | required |
| 30 | syscallap | system-call lists are from 2001 | useful |
| 31 | asciiap | ASCII "being phased out"; UTF-8 won | useful |
| 32 | ctranslationap | `gcc -S` gives 64-bit code | required |
| 33 | gdbap | `--gstabs` no longer works in GDB | required |
| 34 | gdbap | where `break factorial` stops | useful |

*Required* means a reader is misled or stopped; *useful* that the reader is better off
knowing; *minor* that little is lost without it.

## Decisions

By William Emerison Six <billsix@gmail.com>, 2026-12-23:

1. All 34 items get a box.
2. Items 7 (`alloc.s`), 32 and 33 are commands that fail, or give the wrong kind of
   code. The command itself is corrected, with a short box saying what changed. This
   edition already adds `--32` to other commands.
3. The nine plain errors found on the way have a task of their own,
   `tasks/correct-the-plain-errors.md`.
4. The credit line in "The box" is right as written.
5. When the boxes are done here, the changes go to the MIPS version of this book in
   github.com/billsix/spimulator (`pgu/`), which is a fork of it (step 6 of the plan).

## The box

The book already sets such notes as titled boxes, for example "Compatibility Note" in
`docs/source/linking.rst` and "Resident Set Size" in `docs/source/memoryint.rst`. These
use the same directive, with one title throughout, so that a reader learns to know them:

```rst
.. admonition:: Out of Date
   :class: note

   These numbers are from 2004. Memory is now measured in gigabytes; ...

   *Added in 2026 by Bill Six and Claude.*
```

The box goes directly after the statement. Where the same statement appears in several
places, the item says which place gets the box and which a cross-reference.

## Plan

1. Add the boxes, one commit per chapter, and correct the commands of decision 2. The
   original wording stays (`CLAUDE.md`, "Conventions").
2. Say once, near the front of the book, what the boxes are and who wrote them.
3. Re-fetch every address used in a box on the day it is added.
4. Test every command a box gives, in the project's container. The GTK 4 command (item
   27\) needs `gtk4-devel`, which the image lacks; drop the command if it cannot be
   tested.
5. `make html`, `make pdf` and `make epub`, and look at one box in each.
6. **Carry the changes over to spimulator's copy**, github.com/billsix/spimulator
   `pgu/docs/source/`, on a branch there. It is a fork, rewritten for MIPS, so go item
   by item rather than copying files:
   - The quoted words, or some of them, are still in that copy for items 1, 2, 6, 8, 20,
     21, 22, 24, 25, 31 and 32 (searched 2026-12-23). Start with those. In 8 and 32 only
     part of the passage is left.
   - For the other 23 the words are gone, but the same claim may be there in other words
     (links and book lists especially). Read each passage.
   - A box about x86 (registers, `int $0x80`, `--32`, `ldd` output) does not belong in
     the MIPS version. Reword or leave out, and record which.
   - Say near the front of that book, too, what the boxes are. Its gates are
     `make html`, `make pdf` and `make epub` in spimulator.

## How far to trust the list

Researched 2026-12-23 in the project's container: Fedora 45, kernel 7.3.8, GNU as and ld
2.47, gcc 16.2.1, gdb 18.1, on an AMD Ryzen 9 7845HX. Checked a second time, separately:
all 74 quotations are in the book, and items 7, 12, 17, 27 (that the examples fail), 32
and 33 behave as described, as does `brk` in the errors list. In doubt:

- The speeds (items 11, 20, 23) were measured on that one processor.
- Nothing was tried on another distribution, nor under WSL, which item 5 suggests.
- Items 28 and 34 are of medium confidence; each says why.
- Three sites (Intel, MIT Press, UC Davis) refuse automated requests, so their pages may
  still exist.

## The list in full

Quotations are in curly quotes and exact, apart from line breaks.

### Introduction (intro.rst)

#### 1. Mailing list address — docs/source/intro.rst, section "Welcome to Programming"

- **The book says:** “list for this book where readers can discuss and get help with
  what they are reading”, with the page
  “http://mail.nongnu.org/mailman/listinfo/pgubook-readers”.
- **Out of date because:** the page returns 404. The list page is now
  https://lists.nongnu.org/mailman/listinfo/pgubook-readers (200). The archive index,
  https://lists.gnu.org/archive/html/pgubook-readers/, shows messages in only five
  months since the end of 2022.
- **Proposed box:** The page for this mailing list has moved to
  https://lists.nongnu.org/mailman/listinfo/pgubook-readers. As of 2026 the list still
  exists but is very quiet, so you may wait a long time for an answer. Its old messages
  are still worth searching.
- **Confidence:** high for the address. The messages themselves were not read, so some
  of the recent ones may be spam.
- **Importance:** useful

#### 2. K-12 Linux Project — docs/source/intro.rst, section "Welcome to Programming"

- **The book says:** “I highly suggest you try to find help from the K-12 Linux
  Project.”
- **Out of date because:** http://www.k12linux.org/ shows only a web server test page
  (403). Its Fedora wiki page, https://fedoraproject.org/wiki/K12Linux, has a roadmap
  that stops in 2008.
- **Proposed box:** The K-12 Linux Project is no longer active, and its website is gone.
  A school no longer needs special machines to teach this book. Linux can be started
  from a USB stick without changing the computer, or run in a window inside Windows or
  macOS with a program called a virtual machine. Both ways are free. The computer must
  have an Intel or AMD type of processor.
- **Confidence:** high that the site is gone; medium that no successor project exists.
- **Importance:** useful

#### 3. Beginner's guide and user groups — docs/source/intro.rst, section "Your Tools"

- **The book says:** “http://rute.sourceforge.net/” and “A listing of GNU/Linux User's
  Groups is available at http://www.linux.org/groups/”.
- **Out of date because:** the first address now leads to a general SourceForge
  directory, and the second returns 404.
- **Proposed box:** Both of these addresses have stopped working. A good free
  replacement for the guide is *The Linux Command Line* by William Shotts, at
  https://linuxcommand.org/tlcl.php. There is no longer one central list of user groups;
  search for "Linux user group" with the name of your town, or use the forum of the
  distribution you install.
- **Confidence:** high for the dead links; medium for "no central list" (none was found,
  which is not proof).
- **Importance:** useful

#### 4. Which distribution and which processor — docs/source/intro.rst, section "Your Tools"

- **The book says:** “All of these programs have been tested using Red Hat Linux 8.0,
  and should work with any other GNU/Linux distribution, too.” The footnote says
  “GNU/Linux distributions for the Power Macintosh, the Alpha processor, or other
  processors will not work with this book.”
- **Out of date because:** Red Hat Linux 8.0 dates from September 2002 and the product
  line ended with version 9 (https://en.wikipedia.org/wiki/Red_Hat_Linux). Distributions
  are now 64-bit; Debian 13 (2025) no longer has an installer for 32-bit PCs
  (https://www.debian.org/releases/trixie/release-notes/). The common "other processor"
  today is ARM.
- **Proposed box:** Red Hat Linux 8.0 came out in 2002 and is no longer available. The
  programs in this edition were run on Fedora 45 in 2026. Linux for PCs is now 64-bit,
  while this book teaches the older 32-bit instructions, which 64-bit Intel and AMD
  processors can still run. That is why the commands in this edition have extra options
  such as `--32`. The processors that will not work with this book are now mostly ARM
  ones, which are found in Apple's newer Macs, in the Raspberry Pi and in most
  telephones.
- **Confidence:** high. "Most telephones" and the ARM examples are general knowledge,
  not looked up. The Linux kernel can be started with 32-bit support off
  (`ia32_emulation`, https://docs.kernel.org/admin-guide/kernel-parameters.html); no
  distribution was checked for this.
- **Importance:** required

#### 5. Telnet, PuTTY, Knoppix: ways to get a Linux system — docs/source/intro.rst, section "Your Tools"

- **The book says:** “If you use Windows, you already have a telnet client”;
  “http://www.chiart.greenend.co.uk/~sgtatham/putty/”; “NiftyTelnet is my favorite.”;
  “GNU/Linux distribution that boots from CD so that you don't have to actually install
  it.”
- **Out of date because:** Microsoft lists the Telnet client as deprecated in November
  2026 and due for removal
  (https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features), and it was
  already an optional extra. Telnet does not encrypt passwords. The PuTTY host name is
  misspelled ("chiart") and that host is not PuTTY's; the real one is
  https://www.chiark.greenend.org.uk/~sgtatham/putty/. The last freely downloadable
  Knoppix found is 9.1, from 2021 (https://www.knopper.net/knoppix/knoppix910-en.html).
- **Proposed box:** Do not use telnet: it sends your password over the network where
  others can read it. Its replacement is called ssh. Windows, macOS and Linux all have
  an `ssh` command, and PuTTY is at https://www.chiark.greenend.org.uk/~sgtatham/putty/
  (the address above is wrong). You may not need a remote account at all. On Windows you
  can install Linux beside your other programs with the Windows Subsystem for Linux
  (https://learn.microsoft.com/en-us/windows/wsl/install), and most distributions can
  now be started from a USB stick without installing them.
- **Confidence:** high for telnet and PuTTY. The book's 32-bit programs were not tried
  under the Windows Subsystem for Linux.
- **Importance:** required (the PuTTY address leads to a stranger's site)

### Computer Architecture (memory.rst)

#### 6. How much memory a computer has — docs/source/memoryint.rst, section "Every Memory Address is a Lie"

- **The book says:** “It's usually between 16 and 512 Megabytes on modern computers.”
- **Also in:** memory.rst, "Structure of Computer Memory": “For example, if you have 256
  megabytes of computer memory”; memoryint.rst, same section as the main quotation:
  “let's say you only have 16 Megabytes of physical memory”.
- **Where the box goes:** the main box after the passage in memoryint.rst; a
  one-sentence version in memory.rst, which the reader meets first. The "16 Megabytes"
  example needs nothing if the main box precedes it.
- **Out of date because:** in the Steam Hardware Survey for November 2026
  (https://store.steampowered.com/hwsurvey/), 41.39% of computers had 16 GB, 37.38% had
  32 GB and 7.26% had 8 GB.
- **Proposed box:** These numbers are from 2004. Memory is now measured in gigabytes; a
  gigabyte is 1024 megabytes. In a survey of people who play computer games, made in
  November 2026, about four in ten computers had 16 gigabytes, and nearly as many had
  32\. Everything else in this explanation still holds, however much memory you have.
- **Short box for memory.rst:** Computers now have far more memory than this. A computer
  with 16 gigabytes, a common size in 2026, has about 17 billion of these storage
  locations. (16 × 1024 × 1024 × 1024 = 17,179,869,184.)
- **Confidence:** high. The survey covers players who chose to take part, so office
  computers may have less.
- **Importance:** required (the maintainer's own example)

### Your First Programs (firstprog.rst)

#### 7. Commands and options for a 64-bit system — docs/source/firstprog.rst, section "Entering in the Program"

- **The book says:** “as --32 exit.s -o exit.o”, without explaining `--32`. Also
  memoryint.rst, "A Simple Memory Manager": “as alloc.s -o alloc.o”, where the option is
  missing.
- **Where the box goes:** after the first `as` and `ld` commands in firstprog.rst. In
  memoryint.rst, correct the command to `as --32 alloc.s -o alloc.o` or add a one-line
  box.
- **Out of date because:** tested: `as alloc.s -o alloc.o` stops with 12 "invalid
  instruction suffix" errors, and with `--32` it assembles and the program runs. Without
  the options factorial.s fails in the same way, and mixing the two kinds gives "i386
  architecture of input file ... is incompatible with i386:x86-64 output".
- **Proposed box:** The original book had no `--32` and no `-m elf_i386`, because every
  PC was a 32-bit one. On today's 64-bit systems the assembler and linker make 64-bit
  programs unless told otherwise. `--32` tells `as`, and `-m elf_i386` tells `ld`, to
  make the 32-bit programs this book teaches. If you see "invalid instruction suffix" or
  "incompatible with i386:x86-64 output", you have probably left one of them out.
- **Box for memoryint.rst, if the command is not corrected:** On a 64-bit system this
  command fails. Use `as --32 alloc.s -o alloc.o` instead.
- **Confidence:** high.
- **Importance:** required

#### 8. "64-bit processors are not widely used" — docs/source/firstprog.rst, footnote in section "Going Further"

- **The book says:** “However, these processors are not widely used, and are not covered
  in this book.”
- **Also in:** memory.rst, "Some Terms": “On the computers we are using, registers are
  each four bytes long.” and “x86 processors have four-byte words.” and “x86 processors
  can access up to 4294967296 bytes if enough memory is installed.”; memoryint.rst, "How
  a Computer Views Memory": “On x86 processors, a word is four bytes long.”
- **Where the box goes:** the main box in memory.rst, "Some Terms", where a beginner
  first meets the claim; a one-line box or a cross-reference at the firstprog.rst
  footnote; nothing in memoryint.rst.
- **Out of date because:** PC processors and distributions are now 64-bit (see item 4),
  and the survey in item 6 shows that most PCs have more memory than 4294967296 bytes (4
  gigabytes).
- **Proposed box:** This describes the 32-bit x86 processors for which the book was
  written. The processors in today's PCs are 64-bit: their registers are eight bytes
  long, and they can use far more than 4294967296 bytes of memory. They can also run
  32-bit programs, and that is what you will write in this book. So for every program
  here, a register and a word are four bytes long, just as the text says.
- **Short box for the footnote:** This is no longer true. Nearly every PC sold today has
  such a processor. The book still does not cover the 64-bit registers.
- **Confidence:** high. "Nearly every" has no exact figure behind it.
- **Importance:** required

#### 9. `int $0x80` and system call numbers — docs/source/firstprog.rst, section "Outline of an Assembly Language Program"

- **The book says:** “The next instruction is the "magic" one.” (the `int $0x80`
  instruction).
- **Where the box goes:** here, with a cross-reference from the table of calls in
  syscallap.rst.
- **Out of date because:** 64-bit programs use the `syscall` instruction with other
  registers and other numbers (https://man7.org/linux/man-pages/man2/syscall.2.html).
  The kernel headers give exit 60, read 0 and write 1, against 1, 3 and 4 in the book.
  All the book's numbers were compared with the 32-bit header and are correct. Tested: a
  64-bit exit program with `movq $60, %rax` and `syscall` returned the status it was
  given.
- **Proposed box:** This is how 32-bit programs call Linux, and it still works. 64-bit
  programs do it differently: they use an instruction named `syscall`, they pass the
  values in other registers, and the numbers are different. For example, exit is number
  1 here but number 60 in a 64-bit program. If you read newer assembly programs, or look
  up a system call number on the web, check first whether it is for 32-bit (often called
  i386) or 64-bit (x86-64).
- **Confidence:** high.
- **Importance:** useful

### All About Functions (functions.rst)

#### 10. Calling convention — docs/source/functions.rst, section "How Functions Work"

- **The book says:** “because it is the standard for Linux platforms.”
- **Also in:** functions.rst, "Assembly-Language Functions using the C Calling
  Convention": “you should check out the documents available at
  http://www.linuxbase.org/spec/refspecs/”.
- **Where the box goes:** after the description of the convention in "Assembly-Language
  Functions using the C Calling Convention", because the reader needs the description
  first. Cross-references may be useful in otherlang.rst and ctranslationap.rst.
- **Out of date because:** the 64-bit standard passes the first six whole-number
  parameters in registers (https://gitlab.com/x86-psABIs/x86-64-ABI). Tested: gcc's
  64-bit output for a call with two parameters puts them in %edi and %esi and pushes
  neither.
- **Proposed box:** This is the calling convention for 32-bit Linux programs, and it is
  right for every program in this book. 64-bit Linux programs use another one: the first
  six whole-number parameters go into registers (%rdi, %rsi, %rdx, %rcx, %r8 and %r9),
  and only the rest are pushed onto the stack. The ideas of a stack frame, a return
  address and saved registers stay the same. The full descriptions are now kept at
  https://gitlab.com/x86-psABIs/i386-ABI (32-bit) and
  https://gitlab.com/x86-psABIs/x86-64-ABI (64-bit).
- **Confidence:** high. The old specification address still answers, but behind an
  anti-robot page, so its contents were not seen.
- **Importance:** required

#### 11. %ebp is "a lot faster" — docs/source/functions.rst, section "Assembly-Language Functions using the C Calling Convention"

- **The book says:** “architecture makes using the %ebp register a lot faster.”
- **Out of date because:** tested: loads from `8(%ebp)` and `8(%ebx)` took the same time
  (0.087 ns each when independent, 0.769 ns each when every load waited for the one
  before).
- **Proposed box:** On current processors %ebp is no faster than another register for
  this. When we timed both in 2026, there was no difference. The reason to use %ebp is
  that everybody does: people who read your program, and tools such as debuggers, expect
  to find the stack frame there.
- **Confidence:** high for the processor tested; it is one AMD model.
- **Importance:** useful

### Sharing Functions with Code Libraries (linking.rst)

#### 12. Output of `ldd` and where libraries live — docs/source/linking.rst, section "How Dynamic Libraries Work"

- **The book says:** “libc.so.6 => /lib/libc.so.6 (0x4001d000) /lib/ld-linux.so.2 =>
  /lib/ld-linux.so.2 (0x400000000)”
- **Also in:** linking.rst, "Finding Information about Libraries": “Most of your system
  libraries are in `/usr/lib` or `/lib`.”
- **Out of date because:** tested: `ldd` now prints a first line
  `linux-gate.so.1 (0xf7f50000)` and gives other addresses at each run. On Fedora `/lib`
  holds the 32-bit libraries and `/lib64` the 64-bit ones. The 32-bit `libc.so` that
  `-lc` needs is in a separate package there (`glibc-devel.i686`, tested with
  `rpm -qf`).
- **Proposed box:** Your output will look a little different. There is one more line,
  `linux-gate.so.1`, which is a small library supplied by Linux itself and not by a
  file, and the numbers in parentheses change each time you run the command. A 64-bit
  system keeps two sets of libraries. On Fedora the 32-bit ones, which our programs use,
  are in `/lib` and the 64-bit ones are in `/lib64`; other distributions use other
  directories. If the linker cannot find `-lc`, install the 32-bit C library for
  developers. On Fedora its name is `glibc-devel.i686`.
- **Confidence:** high for Fedora. Package names and directories on Debian and Ubuntu
  were not tested.
- **Importance:** required (a missing 32-bit library stops the reader)

#### 13. Sizes of `long` and of pointers — docs/source/linking.rst, section "Finding Information about Libraries"

- **The book says:** “A `long` is also an integer number (4 bytes on an x86 processor).”
- **Out of date because:** in 64-bit Linux programs `long` and pointers are 8 bytes and
  `int` stays 4 (https://gitlab.com/x86-psABIs/x86-64-ABI).
- **Proposed box:** These sizes are right for 32-bit programs, the kind in this book. In
  a 64-bit Linux program a `long` and a pointer are each 8 bytes, while an `int` is
  still 4. Remember this if you call your assembly language functions from a C program:
  both must be built as 32-bit programs. The `gcc` option for that is `-m32`.
- **Confidence:** high.
- **Importance:** useful

#### 14. Further reading on dynamic linking — docs/source/linking.rst, section "Building a Dynamic Library" (the list of links)

- **The book says:** “http://www.benyossef.com/presentations/dlink/”,
  “http://www.linuxjournal.com/article.php?sid=1059”,
  “http://www.cs.ucdavis.edu/~haungs/paper/node10.html”,
  “http://www.iecc.com/linker/linker10.html”,
  “http://linux4u.jinr.ru/usoft/WWW/www_debian.org/Documentation/elf/node21.html”
- **Out of date because:** each was fetched; four return 404 and the UC Davis page
  returns 403.
- **Proposed box:** These links have stopped working. The two Linux Journal articles are
  now at https://www.linuxjournal.com/article/1059 and
  https://www.linuxjournal.com/article/1060. For a thorough explanation of shared
  libraries, read *How To Write Shared Libraries* by Ulrich Drepper, at
  https://www.akkadia.org/drepper/dsohowto.pdf. The manual page for the dynamic linker
  is at https://man7.org/linux/man-pages/man8/ld.so.8.html.
- **Confidence:** high (all four replacements answered on 2026-12-23).
- **Importance:** useful

### Intermediate Memory Topics (memoryint.rst)

#### 15. Fixed addresses of program and stack — docs/source/memoryint.rst, section "The Memory Layout of a Linux Program"

- **The book says:** “The last byte that can be addressed on Linux is location
  0xbfffffff.”
- **Also in:** memoryint.rst, "Every Memory Address is a Lie": “your computer thinks
  that it was loaded at memory address 0x0804800, and that its stack starts at
  0xbffffff.” (Both numbers there also lack a digit.)
- **Out of date because:** tested: in three runs the stack of a 32-bit program was at
  ff930000-ff951000, ffcf3000-ffd14000 and ffb45000-ffb66000. The program file starts at
  0x08048000, but its `.text` section is at 0x08049000 (`readelf`). Linux chooses stack
  and heap addresses at random on purpose
  (https://docs.kernel.org/admin-guide/sysctl/kernel.html, `randomize_va_space`); the
  system break was at 0x9a2e000 although `.bss` ended at 0x0804b010.
- **Proposed box:** The order described here is still right, but the numbers are not. On
  a 64-bit Linux system, the stack of a 32-bit program starts near 0xffffffff, not at
  0xbfffffff. The exact place is different each time the program runs. Linux does this
  on purpose, because a program is harder to attack when nobody can know in advance
  where its stack is. For the same reason the first system break is not directly after
  the `.bss` section but some random distance higher. Never write such an address into
  your program as a fixed number.
- **Confidence:** high.
- **Importance:** required

#### 16. Swap partition — docs/source/memoryint.rst, section "Every Memory Address is a Lie"

- **The book says:** “The answer is yes, but only if you have set up a swap partition.”
- **Out of date because:** Fedora has by default used compressed swap space in memory
  since Fedora 33 (https://fedoraproject.org/wiki/Changes/SwapOnZRAM), and Ubuntu has
  used a swap file since 17.04
  (https://www.omgubuntu.co.uk/2016/12/ubuntu-17-04-drops-swaps-swap-partitions-swap-files,
  a news report).
- **Proposed box:** Swap space no longer has to be a partition, and you seldom need to
  set it up yourself. Some distributions, such as Ubuntu, use an ordinary file for it.
  Others, such as Fedora, do not use the disk by default: they compress pages that are
  not being used and keep them in a part of physical memory. The principle is the same
  in each case.
- **Confidence:** high for the two distributions when those pages were written; the
  newest Ubuntu installer was not run.
- **Importance:** useful

#### 17. "RSS" column in `top` — docs/source/memoryint.rst, box "Resident Set Size" in section "Every Memory Address is a Lie"

- **The book says:** “The resident set size is listed under the column labelled "RSS".”
- **Out of date because:** tested: the heading printed by `top` is `RES`. `ps` uses
  `RSS`.
- **Proposed box:** In current versions of `top` this column is labelled "RES". The
  program `ps` still calls it "RSS".
- **Confidence:** high.
- **Importance:** minor

#### 18. How `malloc` gets memory — docs/source/memoryint.rst, section "Getting More Memory"

- **The book says:** “If not, it calls the `brk` system call to request more memory.”
- **Out of date because:** the statement is right for the book's own `allocate`, but
  real allocators also use `mmap`. Tested with `strace`: `malloc(100)` used `brk` and
  `malloc(1000000)` used `mmap`. The manual page says to avoid `brk`
  (https://man7.org/linux/man-pages/man2/brk.2.html).
- **Proposed box:** The memory manager we are about to write uses only `brk`, which
  keeps it simple. The `malloc` function in today's C library uses `brk` for small
  requests, but for large ones it uses another system call, `mmap`. `mmap` gives the
  program a separate piece of memory, which can be handed back to Linux by itself. New
  programs should call `malloc` or `mmap` and leave `brk` alone.
- **Confidence:** high.
- **Importance:** useful

#### 19. Links on memory — docs/source/memoryint.rst, section "More Information" (the list of links)

- **The book says:** “http://linuxassembly.org/startup.html” and
  “http://cne.gmu.edu/modules/vm/”
- **Out of date because:** linuxassembly.org now belongs to an unrelated site, and
  cne.gmu.edu no longer exists.
- **Proposed box:** Two of these links no longer work. The article on how Linux starts a
  program is now at https://asm.sourceforge.net/articles/startup.html. In place of the
  virtual memory course, read the introduction in the Linux kernel's own documentation:
  https://docs.kernel.org/admin-guide/mm/concepts.html.
- **Confidence:** high.
- **Importance:** useful

### Counting Like a Computer (counting.rst)

#### 20. Floating point is much slower — docs/source/counting.rst, section "Floating-point Numbers"

- **The book says:** “You should note that it takes most computers a lot longer to do
  floating-point arithmetic than it does integer arithmetic.”
- **Out of date because:** tested, one instruction waiting for the last: integer add
  0.19 ns, floating-point add 0.58; integer multiply 0.58, floating-point multiply 0.58;
  integer divide 1.7, floating-point divide 2.1.
- **Proposed box:** This is mostly no longer true. When we timed a PC in 2026,
  multiplying floating-point numbers took the same time as multiplying integers, and
  dividing took only a little longer. Adding was about three times slower, but still
  took less than a billionth of a second. Programs that need great speed, such as games
  and scientific programs, use floating-point numbers all the time. The better reason to
  choose integers is that they are exact.
- **Confidence:** high for the processor tested (single precision, SSE instructions).
  Very small processors without floating-point hardware are still slow at it.
- **Importance:** required

#### 21. Link on byte order — docs/source/counting.rst, section "Order of Bytes in a Word"

- **The book says:** “http://www.rdrop.com/~cary/html/endian_faq.html”
- **Out of date because:** it returns 404. An archived copy and the original article
  both answer.
- **Proposed box:** This page is gone, but a copy is kept at
  https://web.archive.org/web/20041209102705/http://www.rdrop.com/~cary/html/endian_faq.html.
  The article that gave big-endian and little-endian their names is at
  https://www.rfc-editor.org/ien/ien137.txt.
- **Confidence:** high.
- **Importance:** minor

### Optimization (optimization.rst)

#### 22. Inlining and what compilers can do — docs/source/optimization.rst, section "Local Optimizations"

- **The book says:** “often impossible for compilers to do optimizations across
  function-call boundaries.” and “many functions, like recursive functions, which cannot
  be inlined”
- **Out of date because:** gcc considers every function for inlining at `-O2`
  (https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html, `-finline-functions`).
  Tested with gcc 16 `-O2`: it inlined a small function without being asked, turned a
  recursive factorial into a loop, and replaced `factorial(5)` by the number 120.
- **Proposed box:** Compilers have become much better at this. When you ask `gcc` to
  optimize with `-O2`, it inlines small functions by itself. It can even turn some
  recursive functions into loops: given a recursive factorial in C, it replaced the call
  `factorial(5)` with the number 120 and left no call at all. In a compiled language,
  write clear functions and let the compiler do this work. In assembly language you
  still have to do it yourself.
- **Confidence:** high.
- **Importance:** required

#### 23. Speed of the addressing modes — docs/source/optimization.rst, section "Local Optimizations"

- **The book says:** “Direct is the next fastest, indirect is next, and base pointer and
  indexed indirect are the slowest.”
- **Also in:** same section, “the first element can be accessed the quickest”;
  ctranslationap.rst, "Variables and Assignment": “accessing the global variable takes
  fewer machine cycles than accessing the local variable.”; and item 11.
- **Where the box goes:** here; a cross-reference from ctranslationap.rst.
- **Out of date because:** tested: independent loads took 0.086 to 0.087 ns in all five
  memory modes. When each load waited for the previous one, indirect and base pointer
  were equal (0.77 ns) and indexed was slightly slower (0.96 ns).
- **Proposed box:** Immediate and register addressing are still the fastest, because
  they do not use memory. The modes that do use memory now take almost the same time, so
  an offset of 0 gains you nothing. What matters far more is where the data is. The
  processor keeps copies of recently used memory in small, fast memories called caches.
  Data found there arrives many times sooner than data from main memory, so programs run
  faster when they use the same data, or data close to it, again and again.
- **Confidence:** high for the modes on the processor tested. "Many times sooner" is
  general knowledge; cache misses were not timed.
- **Importance:** useful

#### 24. Several processors in one computer — docs/source/optimization.rst, section "Global Optimization"

- **The book says:** “the better it can take advantage of multiprocessor and clustered
  computer configurations.”
- **Out of date because:** this reads as something rare. In the Steam survey for
  November 2026 (https://store.steampowered.com/hwsurvey/) 29.00% of computers had 8
  processor cores, 27.13% had 6, and 0.02% had one.
- **Proposed box:** When this was written, a computer with several processors was
  unusual. Today the chip in almost every PC and telephone contains several complete
  processors, called cores, which work at the same time; six or eight is common in a PC.
  A program does not use them by itself. Unless it is written to divide its work, it
  runs on one core while the others are idle. This makes parallelization much more
  important than it was in 2004.
- **Confidence:** high for PCs; the telephone part is general knowledge.
- **Importance:** required

### Moving On from Here (wherenext.rst)

#### 25. Books with newer editions — docs/source/wherenext.rst, sections "From the Bottom Up" to "Specialized Topics"

- **The book says:** “*The Art of Computer Programming* by Donald Knuth (3 volume set -
  volume 1 is the most important)”; “*Thinking in Java* by Bruce Eckel, available online
  at http://www.mindview.net/Books/TIJ/”; “*Applied Cryptography* by Bruce Schneier”;
  and others.
- **Out of date because:** newer editions were confirmed for *Introduction to
  Algorithms* (4th, 2022), *Modern Operating Systems* (5th, 2022), *Computer
  Architecture* (7th, 2025), *Advanced Programming in the UNIX Environment* (3rd, 2013),
  *Refactoring* (2nd, 2018), *Programming Perl* (4th, 2012) and *The C++ Programming
  Language* (4th, 2013). Knuth's set also has volumes 4A and 4B
  (https://cs.stanford.edu/~knuth/taocp.html). The *Thinking in Java* page is 404; its
  author's later book is https://leanpub.com/onjava8.
- **Proposed box:** Most of these are still good books, but many have newer editions, so
  look for the latest one before you buy. *The Art of Computer Programming* now also has
  volumes 4A and 4B. For books about one language the age matters most, because the
  languages have changed. For Java, Bruce Eckel's later book is *On Java 8*. For Python,
  the current *Think Python* is free at https://allendowney.github.io/ThinkPython/. Do
  not take methods for protecting real secrets from *Applied Cryptography*, which is
  from the 1990s; the same author's *Cryptography Engineering* (2010) is newer.
- **Confidence:** high for the editions listed; books not named here were not checked.
  The date of *Applied Cryptography* is general knowledge.
- **Importance:** useful

#### 26. Assembly language websites — docs/source/wherenext.rst, section "Further Resources on Assembly Language"

- **The book says:** “http://www.linuxassembly.org/ - a great resource for Linux
  assembly language programmers”
- **Also in:** the same list: “http://www.x86.org/”, “http://webster.cs.ucr.edu/”,
  “http://www.intel.com/design/pentium/manuals/”, “http://www.janw.easynet.be/”
- **Out of date because:** linuxassembly.org is now an unrelated site that reviews
  technology products. x86.org leads to a server that no longer exists, janw.easynet.be
  does not exist, and the Intel address returns 403. The Webster address still redirects
  to its new home.
- **Proposed box:** Several of these sites have gone, and http://www.linuxassembly.org/
  now belongs to somebody else. Its old contents are at https://asm.sourceforge.net/.
  Intel's manuals are at
  https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html.
  *The Art of Assembly* is at https://www.plantation-productions.com/Webster/. To learn
  how to make programs fast on current processors, see Agner Fog's free manuals at
  https://www.agner.org/optimize/.
- **Confidence:** high. The Intel page refuses automated requests, so it was confirmed
  only through search results.
- **Importance:** required (one link is in the hands of an unrelated site)

### GUI Programming (guiap.rst)

#### 27. The GNOME example programs cannot be built as written — docs/source/guiap.rst, section "A Simple GNOME Program in Several Languages"

- **The book says:** “gcc gnome-example.o `gnome-config --libs gnomeui` \\ -o
  gnome-example”; “gcc gnome-example-c.c `gnome-config --cflags \ --libs gnomeui` -o
  gnome-example-c”; “To run it type `python gnome-example.py`.”
- **Out of date because:** tested: `gnome-config: command not found`; linking the
  assembly program fails with undefined references to `gnome_init`, `gtk_signal_connect`
  and others; Python stops with `No module named 'gtk'`. GNOME dropped these libraries
  for GNOME 3 (https://wiki.gnome.org/Attic/LibgnomeMustDie). The C listing in this
  edition is already a GTK 4 program, so the old command cannot build it, and “The
  following is the same program written in the C language.” is no longer accurate.
- **Proposed box:** The assembly language and Python programs in this appendix use GNOME
  libraries from about 2002, which GNOME no longer uses, so they will not build or run
  on a current system. Read them to see how a graphical program is put together. The C
  program has been rewritten for GTK 4, the current library, so its functions have other
  names than the ones explained here. Build it with
  `gcc -Wall $(pkg-config --cflags gtk4) gnome-example-c.c -o gnome-example-c $(pkg-config --libs gtk4)`.
  You need the GTK 4 package for developers, called `gtk4-devel` on Fedora. GTK has its
  own introduction at https://docs.gtk.org/gtk4/getting_started.html.
- **Confidence:** high for the failures. The GTK 4 command is the one in src/Makefile,
  but it was not run: the project's image has `gtk4` and not `gtk4-devel`. Fedora 45
  still offers a later GNOME 2 package, `libgnomeui` 2.24.5; whether the assembly
  program could be adapted to it was not tried.
- **Importance:** required

#### 28. GUI builders — docs/source/guiap.rst, section "GUI Builders"

- **The book says:** “The main GUI builder for GNOME applications is called GLADE. GLADE
  ships with most Linux distributions.” and “Borland has a range of tools that will
  build GUIs quickly and easily on Linux and”
- **Out of date because:** Glade's last release was in August 2022
  (https://en.wikipedia.org/wiki/Glade_Interface_Designer). Cambalache, which supports
  GTK 4, reached version 1.0 in March 2026. Borland's Linux product (Kylix) was
  discontinued, and its Windows tools now belong to Embarcadero.
- **Proposed box:** GLADE is no longer developed; its last release was in 2022. A newer
  tool for GNOME programs is called Cambalache. For programs that use the Qt library
  there is Qt Widgets Designer (https://doc.qt.io/qt-6/qtdesigner-manual.html). Borland
  no longer sells its tools, and the Linux version was given up. Many programmers now
  write the screen layout as text instead of drawing it.
- **Confidence:** medium. These facts come from secondary sources, and the last sentence
  is general knowledge; it can be dropped.
- **Importance:** useful

### Common x86 Instructions (instructionsap.rst)

#### 29. Intel and GNU manuals — docs/source/instructionsap.rst, section "Where to Go for More Information"

- **The book says:** “important ones are their *IA-32 Intel Architecture Software
  Developer's Manual* in its three volumes”
- **Also in:** same section:
  “http://www.gnu.org/software/binutils/manual/gas-2.9.1/as.html” and
  “http://www.gnu.org/software/binutils/manual/ld-2.9.1/ld.html”
- **Out of date because:** the four Intel addresses return 403 and the two GNU ones 404.
  The Intel manual has a new name and four volumes.
- **Proposed box:** All of these links have stopped working. The Intel manual is now
  called *Intel 64 and IA-32 Architectures Software Developer's Manual*, and it is free
  at
  https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html.
  Volume 1 describes the processor in general, volume 2 lists every instruction, volume
  3 is for people who write operating systems, and volume 4 lists special registers. The
  manuals for the GNU assembler and linker are at
  https://sourceware.org/binutils/docs/as/ and https://sourceware.org/binutils/docs/ld/.
- **Confidence:** high for the GNU links; the Intel page was confirmed only through
  search results.
- **Importance:** required

### Important System Calls (syscallap.rst)

#### 30. Where to look up system calls — docs/source/syscallap.rst, the two links to lists of calls

- **The book says:** “http://www.lxhp.in-berlin.de/lhpsyscal.html” and
  “http://www.faqs.org/docs/kernel_2_4/lki-2.html#ss2.11”
- **Out of date because:** both pages still open, but they describe the Linux 2.x
  kernels of about 2001. The current list is
  https://man7.org/linux/man-pages/man2/syscalls.2.html.
- **Proposed box:** These two pages describe Linux as it was in about 2001. The calls in
  the table above still work with the same numbers in 32-bit programs, but Linux has
  gained many more since. The current list, with a page on each call, is at
  https://man7.org/linux/man-pages/man2/syscalls.2.html. It is written for C
  programmers, but it gives the parameters in the order in which you put them into the
  registers. For how a call travels through a newer kernel, read
  https://lwn.net/Articles/604287/.
- **Confidence:** high for the book's calls. For some calls not in the book, the C
  function and the system call differ in their parameters.
- **Importance:** useful

### Table of ASCII Codes (asciiap.rst)

#### 31. Unicode and UTF-8 — docs/source/asciiap.rst, text after the table

- **The book says:** “ASCII is actually being phased out in favor of an international
  standard known as Unicode” and “The most common is UTF-8 and UTF-32.”
- **Also in:** memory.rst, "Some Terms": “the computer uses ASCII code tables to
  translate the numbers you are sending it into letters”; a cross-reference is enough
  there.
- **Out of date because:** the change has happened. UTF-8 was used by 99% of websites
  whose encoding is known, on 31 August 2026
  (https://w3techs.com/technologies/overview/character_encoding).
- **Proposed box:** This change is complete, and UTF-8 won. In 2026 about 99 out of 100
  websites used it, and it is the normal choice for text on Linux. UTF-32 is rarely used
  for files. Every ASCII text is also a correct UTF-8 text, so the programs in this book
  work unchanged with English letters. A letter such as é takes two bytes, so in UTF-8
  the number of bytes is not always the number of letters.
- **Confidence:** high. "Rarely used for files" is general knowledge.
- **Importance:** useful

### C Idioms in Assembly Language (ctranslationap.rst)

#### 32. `gcc -S` gives 64-bit code — docs/source/ctranslationap.rst, section "Getting GCC to Help"

- **The book says:** “gcc -S file.c”
- **Out of date because:** tested: on a 64-bit system the result uses `pushq %rbp` and
  takes parameters from %edi and %esi. `gcc -m32 -S -O0 file.c` gives code like the
  book's. The passage “This is to increase memory and cache efficiency by double-word
  aligning variables.” is also old: gcc now emits `andl $-16, %esp`, which is 16-byte
  alignment.
- **Proposed box:** On a 64-bit system this command gives 64-bit assembly language,
  which does not look like the code in this book. Use `gcc -m32 -S file.c` to get 32-bit
  code. The `-m32` option asks for a 32-bit program, as `--32` does for `as`. You will
  also see lines beginning with `.cfi`; they are notes for debuggers, and you can ignore
  them. The compiler now rounds %esp down to a multiple of 16, not 8.
- **Confidence:** high. A file that includes `stdio.h` also needs the 32-bit C library
  for developers (item 12).
- **Importance:** required

### Using the GDB Debugger (gdbap.rst)

#### 33. `--gstabs` no longer works with GDB — docs/source/gdbap.rst, section "An Example Debugging Session"

- **The book says:** “add the `--gstabs` option to the `as` command.” and “as -32
  --gstabs maximum.s -o maximum.o”
- **Also in:** gdbap.rst, "LLDB Quick-Reference": “`--gstabs` as before and then run
  `lldb ./maximum`”
- **Where the box goes:** after the command in the first section; the LLDB section needs
  a cross-reference or a corrected command.
- **Out of date because:** GDB 17 announced the end of support for the stabs format and
  GDB 18.1 removed it (https://sourceware.org/gdb/news/). Tested: `as` still accepts
  `--gstabs`, but gdb 18.1 prints "warning: stabs debug information is not supported."
  and "No debugging symbols found", so breaking on a line number and listing the source
  fail. With `-g` the book's session works. LLDB 23.1.8 also ignores stabs: a breakpoint
  on a line stays unresolved, and works with `--gdwarf-5`.
- **Proposed box:** The `--gstabs` option no longer works with new versions of GDB. The
  assembler accepts it without complaint, but GDB 18 and later say "stabs debug
  information is not supported" and cannot show your source code. Use `-g` instead:
  `as --32 -g maximum.s -o maximum.o`. It stores the same kind of information in a newer
  format called DWARF. The rest of this session then works as described, and `-g` works
  with older versions of GDB too.
- **Confidence:** high for GDB 18.1 and LLDB 23.1.8. Older GDB versions were not run.
- **Importance:** required

#### 34. Where `break factorial` stops — docs/source/gdbap.rst, section "Breakpoints and Other GDB Features"

- **The book says:** “This will cause the debugger to break immediately after the
  function call and the function setup (it skips the pushing of %ebp and the copying of
  %esp).”
- **Out of date because:** tested: gdb 18.1, with a program assembled with `-g`, stops
  at `factorial.s:35`, which is `pushl %ebp`, the first instruction of the function.
- **Proposed box:** When you assemble with `-g`, GDB now stops at the first instruction
  of the function, before %ebp is pushed. Type `stepi` twice to get past the two setup
  instructions before you look at the parameters through %ebp.
- **Confidence:** medium. One version and one program were tried, and GDB may choose
  differently for other functions.
- **Importance:** useful

### Borderline

- Marking memory as not executable (memory.rst footnote, “actually mark the regions of
  memory”): "some processors" is now all current PCs, but the footnote is not wrong.
  Tested: code placed in `.data` crashes if the source has a `.note.GNU-stack` section,
  and runs if it has none, as in the book's programs.
- "One instruction at a time" (memory.rst): the text itself says it is simplified. Item
  24 covers cores.
- `xorl` faster than loading zero (counting.rst, optimization.rst): the advice is still
  good; the main reasons now are size (2 bytes against 5) and special treatment by the
  processor.
- Data alignment (optimization.rst): still partly true. Tested: no cost inside a 64-byte
  cache line, about double when a load crosses one.
- `gprof` as "the standard" profiler (optimization.rst): still shipped and it works.
  `perf` is widely used now, but no source was collected.
- “Disk access is slow” (memoryint.rst): still true compared with memory, though SSDs
  answer in microseconds and hard disks in milliseconds.
- `open` (files.rst, syscallap.rst): the C library now calls `openat`, but call 5 still
  works.
- Interpreted languages and byte-codes (otherlang.rst): just-in-time compilers and newer
  languages are missing, but no sentence is false.
- GDB start-up text for version 5.2.1 (gdbap.rst): the book already says that yours will
  differ.
- FDL 1.1: "or any later version" covers version 1.3.
- The year 2038: the book never uses the time calls.
- X Window System against Wayland (guiap.rst): X programs still run.

#### Errors found on the way (wrong from the start, not outdated)

These do not suit an "out of date" box. They are corrected in
`tasks/correct-the-plain-errors.md`.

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

### Links

Fetched on 2026-12-23. "Works" means status 200, possibly after a redirect. fdlap.rst
was not included.

| Link | File | Status | Replacement |
| -- | -- | -- | -- |
| http://savannah.nongnu.org/projects/pgubook/ | index | works |  |
| http://www.bartlettpublishing.com/ | index | works; the front page does not mention this book |  |
| http://mail.nongnu.org/mailman/listinfo/pgubook-readers | intro | 404 | https://lists.nongnu.org/mailman/listinfo/pgubook-readers |
| http://www.k12linux.org/ | intro | 403, server test page | none |
| http://rute.sourceforge.net/ | intro | redirects to a general directory | https://linuxcommand.org/tlcl.php |
| http://www.linux.org/groups/ | intro | 404 | none found |
| http://www.chiart.greenend.co.uk/~sgtatham/putty/ | intro | wrong host, not PuTTY | https://www.chiark.greenend.org.uk/~sgtatham/putty/ |
| http://www.knoppix.org/ | intro | works, minimal page |  |
| http://www.gnu.org/ | intro | works |  |
| http://www.linuxbase.org/spec/refspecs/ | functions | answers with an anti-robot page | https://gitlab.com/x86-psABIs/i386-ABI |
| http://www.gnu.org/software/libc/manual/ | linking | works | https://sourceware.org/glibc/manual/ |
| http://www.benyossef.com/presentations/dlink/ | linking | 404 | https://web.archive.org/web/20041207220656/http://www.benyossef.com/presentations/dlink/ |
| http://www.linuxjournal.com/article.php?sid=1059 | linking | 404 | https://www.linuxjournal.com/article/1059 |
| http://www.linuxjournal.com/article.php?sid=1060 | linking | 404 | https://www.linuxjournal.com/article/1060 |
| http://www.cs.ucdavis.edu/~haungs/paper/node10.html | linking | 403 | see item 14 |
| http://www.iecc.com/linker/linker10.html | linking | 404 | https://linker.iecc.com/ (about the book, no chapters) |
| http://linux4u.jinr.ru/usoft/WWW/www_debian.org/Documentation/elf/node21.html | linking | 404 | https://www.akkadia.org/drepper/dsohowto.pdf |
| http://linuxassembly.org/startup.html | memoryint | 404, domain has a new owner | https://asm.sourceforge.net/articles/startup.html |
| http://cne.gmu.edu/modules/vm/ | memoryint | host does not exist | https://docs.kernel.org/admin-guide/mm/concepts.html |
| http://www.nongnu.org/lkdp/files.html | memoryint | works, old | https://www.kernel.org/doc/gorman/ |
| http://gee.cs.oswego.edu/dl/html/malloc.html | memoryint | works |  |
| http://docs.freebsd.org/44doc/papers/malloc.html | memoryint | works by redirect | https://docs-archive.freebsd.org/44doc/papers/malloc.html |
| http://www.rdrop.com/~cary/html/endian_faq.html | counting | 404 | see item 21 |
| http://www.cs.yale.edu/homes/perlis-alan/quotes.html | wherenext | works |  |
| http://www.htdp.org/ | wherenext | works |  |
| http://www.greenteapress.com/thinkpython/ | wherenext | works, first edition | https://allendowney.github.io/ThinkPython/ |
| http://mitpress.mit.edu/sicp/ | wherenext | 403, blocked or gone | https://web.mit.edu/6.001/6.037/sicp.pdf |
| http://www.mindview.net/Books/TIJ/ | wherenext | 404 | https://leanpub.com/onjava8 (a later book) |
| http://www.catb.org/~esr/writings/taoup/ | wherenext | works |  |
| http://www.linuxassembly.org/ | wherenext | unrelated site | https://asm.sourceforge.net/ |
| http://www.sandpile.org/ | wherenext | works |  |
| http://www.x86.org/ | wherenext | redirects to a host that does not exist | https://archive.org/details/dr_dobbs_journal |
| http://www.drpaulcarter.com/pcasm/ | wherenext | works |  |
| http://webster.cs.ucr.edu/ | wherenext | works by redirect | https://www.plantation-productions.com/Webster/ |
| http://www.intel.com/design/pentium/manuals/ | wherenext, instructionsap | 403 | see item 29 |
| http://www.janw.easynet.be/ | wherenext | host does not exist | https://web.archive.org/web/20041210124345/http://www.janw.easynet.be/ |
| http://www.azillionmonkeys.com/qed/asm.html | wherenext | works |  |
| http://developer.gnome.org/ | guiap | works |  |
| http://developer.intel.com/design/pentium4/manuals/245470.htm, 245471.htm, 245472.htm | instructionsap | 403 | see item 29 |
| http://www.gnu.org/software/binutils/manual/gas-2.9.1/as.html | instructionsap | 404 | https://sourceware.org/binutils/docs/as/ |
| http://www.gnu.org/software/binutils/manual/ld-2.9.1/ld.html | instructionsap | 404 | https://sourceware.org/binutils/docs/ld/ |
| http://www.lxhp.in-berlin.de/lhpsyscal.html | syscallap | works, from 2001 | see item 30 |
| http://www.faqs.org/docs/kernel_2_4/lki-2.html#ss2.11 | syscallap | works, Linux 2.4 | see item 30 |
| http://www.joelonsoftware.com/articles/Unicode.html | asciiap | works by redirect |  |

### Not checked

- Building the GTK 4 example (the image lacks `gtk4-devel`), or adapting the assembly
  example to GNOME 2's `libgnomeui`.
- Any distribution other than Fedora 45, and the Windows Subsystem for Linux.
- Timings on any processor other than one AMD Ryzen; no Intel processor was measured.
- Older GDB versions with `-g`, and the versions in which GDB 17 only warned.
- Current editions of books in wherenext.rst that item 25 does not name.
- Links in fdlap.rst, and in the two draft files that are not part of the book
  (guidelines.rst, cch.rst).
- Whether a page that returned 403 is gone or only refuses automated requests (Intel,
  MIT Press, UC Davis).
