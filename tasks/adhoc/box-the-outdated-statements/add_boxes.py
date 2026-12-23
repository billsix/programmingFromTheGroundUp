#!/usr/bin/env python3
"""Put the approved "Out of Date" boxes into the book.

The words of most boxes are read from ``tasks/box-the-outdated-statements.md``, so
that they are the approved ones; the others, for commands that were corrected and for
cross-references, are in ``OWN_TEXT``.  A box that is already there is left alone.

    python3 tasks/adhoc/box-the-outdated-statements/add_boxes.py CHAPTER...
"""

import pathlib
import re
import sys
import textwrap

ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parents[3]
TASK: pathlib.Path = ROOT / "tasks/box-the-outdated-statements.md"
CREDIT: str = "*Added in 2026 by Bill Six and Claude.*"

#: Boxes whose words are not a "Proposed box" of the task.
OWN_TEXT: dict[str, str] = {
    "alloc": "The original command had no ``--32``. On a 64-bit system it fails without"
    " it; :ref:`firstprogs` explains the option.",
    "gcc": "The original command was ``gcc -S file.c``. On a 64-bit system that gives"
    " 64-bit assembly language, which does not look like the code in this book. The"
    " ``-m32`` option asks for a 32-bit program, as ``--32`` does for ``as``. You will"
    " also see lines beginning with ``.cfi``; they are notes for debuggers, and you can"
    " ignore them. The compiler now rounds %esp down to a multiple of 16, not 8.",
    "gdb": "The original command used ``--gstabs`` in place of ``-g``, which is why the"
    ' text speaks of "stabs". The assembler still accepts that option, but GDB 18 and'
    ' later say "stabs debug information is not supported" and cannot show your source'
    " code. ``-g`` stores the same kind of information in a newer format called DWARF,"
    " and works with older versions of GDB too.",
    "machine-cycles": "On current processors the two take almost the same time. See the"
    " box about addressing modes in :ref:`optimizationch`.",
    "numbers": "64-bit programs use other numbers for these calls. See the box about"
    " ``int $0x80`` in :ref:`assemblyoutline`.",
    "text-codes": "The table used today is UTF-8, which contains ASCII. See the box in"
    " :ref:`asciilisting`.",
}

#: Each box: the item of the task or a key of ``OWN_TEXT``, the chapter, words in the
#: paragraph it follows, and "paragraph", "list" (after the whole list) or
#: "code" (after the code block, for words in it or just before it).
PLACES: list[tuple[str, str, str, str]] = [
    ("1", "intro", "mailman/listinfo/pgubook-readers", "paragraph"),
    ("2", "intro", "K-12 Linux Project", "paragraph"),
    ("3", "intro", "linux.org/groups", "paragraph"),
    ("4", "intro", "tested using Red Hat Linux 8.0", "paragraph"),
    ("5", "intro", "distribution that boots from CD", "paragraph"),
    ("6-short", "memory", "256 megabytes of computer memory", "paragraph"),
    ("8", "memory", "if enough memory is installed", "paragraph"),
    ("7", "firstprog", "typing in the command :: ./exit", "code"),
    ("9", "firstprog", "The ``0x80`` is the interrupt", "paragraph"),
    ("8-short", "firstprog", "these processors are not widely used", "paragraph"),
    ("11", "functions", "register a lot faster", "paragraph"),
    ("10", "functions", "linuxbase.org/spec/refspecs", "list"),
    ("12", "linking", "The numbers in parenthesis may be different", "paragraph"),
    ("13", "linking", "A ``long`` is also an integer number", "paragraph"),
    ("14", "linking", "node21.html", "list"),
    ("15", "memoryint", "is the same as :: movl (%esp), %eax", "code"),
    ("6", "memoryint", "between 16 and 512 Megabytes", "paragraph"),
    ("16", "memoryint", "set up a swap partition", "paragraph"),
    ("17", "memoryint", 'labelled "RSS"', "list"),
    ("18", "memoryint", "it calls the ``brk`` system call to request", "paragraph"),
    ("alloc", "memoryint", "as --32 alloc.s -o alloc.o", "code"),
    ("19", "memoryint", "cne.gmu.edu/modules/vm", "list"),
    ("20", "counting", "a lot longer to do floating-point", "paragraph"),
    ("21", "counting", "endian_faq.html", "paragraph"),
    ("22", "optimization", "impossible for compilers to do", "paragraph"),
    ("23", "optimization", "indexed indirect are the slowest", "paragraph"),
    ("24", "optimization", "multiprocessor and clustered", "paragraph"),
    ("25", "wherenext", "mindview.net/Books/TIJ", "list"),
    ("26", "wherenext", "janw.easynet.be", "list"),
    ("27", "guiap", "To run it type ``python gnome-example.py``", "paragraph"),
    ("28", "guiap", "Borland has a range", "paragraph"),
    ("29", "instructionsap", "manual/ld-2.9.1/ld.html", "paragraph"),
    ("numbers", "syscallap", "return you the information about the", "paragraph"),
    ("30", "syscallap", "kernel_2_4/lki-2.html", "paragraph"),
    ("31", "asciiap", "The most common is UTF-8 and UTF-32", "paragraph"),
    ("text-codes", "memory", "computer uses ASCII code tables", "paragraph"),
    ("machine-cycles", "ctranslationap", "fewer machine cycles", "paragraph"),
    ("gcc", "ctranslationap", "by double-word aligning variables", "paragraph"),
    ("gdb", "gdbap", "as --32 -g maximum.s -o maximum.o", "code"),
    ("34", "gdbap", "skips the pushing of", "paragraph"),
]


def approved_text() -> dict[str, str]:
    """Return the approved words by item, "6-short" for item 6's short box."""
    found: dict[str, str] = {}
    section: str
    for section in re.split(r"\n#### (?=\d+\. )", TASK.read_text())[1:]:
        number: str = section.split(".", 1)[0]
        name: str
        words: str
        for name, words in re.findall(
            r"- \*\*(Proposed box|Short box)[^:]*:\*\*(.*?)(?=\n- \*\*)",
            section,
            re.DOTALL,
        ):
            text: str = " ".join(words.split())
            # Markdown to reStructuredText: `code` to ``code``, and "32\." to "32.".
            text = re.sub(r"`([^`]+)`", r"``\1``", text).replace(r"\.", ".")
            found[number + ("-short" if name == "Short box" else "")] = text
    return found


def box(text: str, indent: str) -> str:
    """Return the admonition holding ``text``, each line after ``indent``."""
    body: str = textwrap.fill(
        text,
        width=72 - len(indent),
        initial_indent="   ",
        subsequent_indent="   ",
        break_long_words=False,
        break_on_hyphens=False,
    )
    whole: str = (
        f".. admonition:: Out of Date\n   :class: note\n\n{body}\n\n   {CREDIT}"
    )
    return textwrap.indent(whole, indent)


def position(lines: list[str], line: int, where: str) -> tuple[int, str]:
    """Return the blank line to put the box after, and the box's indentation."""
    end: int = line
    match where:
        case "paragraph":
            while end < len(lines) and lines[end].strip():
                end += 1
            indent: str = re.match(r" *", lines[line])[0]
        case "list":
            # The list, or the box, ends at the next text in the first column.
            while end < len(lines) and re.match(r"$|-  | ", lines[end]):
                end += 1
            while not lines[end - 1].strip():
                end -= 1
            indent = ""
        case "code":
            while not lines[end].startswith("   "):
                end += 1
            while re.match(r"$|   ", lines[end]):
                end += 1
            while not lines[end - 1].strip():
                end -= 1
            indent = ""
        case _:
            raise ValueError(where)
    return end, indent


def add(chapter: str, texts: dict[str, str]) -> None:
    """Add every box of one chapter to it.

    Raises:
        ValueError: The words that mark a place are not in the chapter just once.
    """
    path: pathlib.Path = ROOT / "docs/source" / f"{chapter}.rst"
    item: str
    of_chapter: str
    words: str
    where: str
    for item, of_chapter, words, where in PLACES:
        if of_chapter != chapter:
            continue
        text: str = path.read_text()
        if " ".join(texts[item].split()) in " ".join(text.split()):
            print(f"{chapter}: item {item}: already there")
            continue
        places: list[re.Match[str]] = list(
            re.finditer(r"\s+".join(map(re.escape, words.split())), text)
        )
        if len(places) != 1:
            raise ValueError(f"{chapter}: item {item}: {len(places)} places")
        lines: list[str] = text.split("\n")
        end: int
        indent: str
        end, indent = position(lines, text[: places[0].start()].count("\n"), where)
        new: str = box(texts[item], indent)
        path.write_text("\n".join([*lines[:end], "", new, *lines[end:]]))
        print(f"{chapter}: item {item}: added")


def main() -> None:
    """Add the boxes of the chapters named on the command line."""
    texts: dict[str, str] = approved_text() | OWN_TEXT
    chapter: str
    for chapter in sys.argv[1:]:
        add(chapter, texts)


if __name__ == "__main__":
    main()
