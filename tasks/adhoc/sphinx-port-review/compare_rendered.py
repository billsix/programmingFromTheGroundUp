"""Compare each chapter's rendered HTML with the upstream XML, all text included.

Unlike ``word_diff.py`` (the first pass, which skipped tables and code), this
reads the built HTML, so it sees what a reader sees: table cells, code
listings (upstream's code entities are expanded from ``upstreamSource/``),
captions, titles and footnotes. Both sides are reduced to words; each stretch
where they differ is written to ``data/rendered/<page>.txt``, and a count is
printed per page.

Inline formatting is compared separately: the phrases upstream marks as
emphasis (``<emphasis>``, ``<citetitle>``) and as code (``<literal>``,
``<filename>``, ``<command>``, ``<function>``) against the HTML's ``<em>`` and
``<code>`` phrases; a phrase upstream formats that the HTML does not is
reported.

Usage: ``python3 compare_rendered.py HTML_DIRECTORY`` (the Sphinx HTML output).
"""

import collections
import difflib
import html
import html.parser
import pathlib
import re
import sys

from word_diff import PAIRS

REPOSITORY: pathlib.Path = pathlib.Path(__file__).resolve().parents[3]
UPSTREAM: pathlib.Path = REPOSITORY / "upstreamSource"
DATA: pathlib.Path = pathlib.Path(__file__).resolve().parent / "data" / "rendered"
NAMED: dict[str, str] = {"lt": "<", "gt": ">", "amp": "&", "percent": "%", "copy": "©"}
CONTEXT: int = 5


def entity_files() -> dict[str, str]:
    """Upstream's code entities: name to the text of the file it names.

    Returns:
        dict[str, str]: entity name to file text, for files that exist.
    """
    master: str = (UPSTREAM / "ProgrammingGroundUp.xml").read_text(errors="replace")
    found: dict[str, str] = {}
    for name, file_name in re.findall(r'<!ENTITY\s+(\S+)\s+SYSTEM\s+"([^"]+)"', master):
        path: pathlib.Path = UPSTREAM / file_name
        if path.is_file() and not file_name.endswith(".xml"):
            found[name] = path.read_text(errors="replace")
    return found


def tokens(text: str) -> list[str]:
    """The words of TEXT, punctuation kept inside words but not around them.

    Args:
        text: plain text.

    Returns:
        list[str]: the words.

    >>> tokens("Hello, (world) -- movl $1, %eax")
    ['Hello', 'world', 'movl', '$1', '%eax']
    >>> tokens("it’s")
    ["it's"]
    """
    found: list[str] = []
    straight: str = text.translate(str.maketrans("‘’“”", "''\"\"")).replace("FIXMEamp", "&")
    for raw in straight.split():
        word: str = raw.strip("\"'`.,;:!?()[]{}“”‘’—–-")
        if word:
            found.append(word)
    return found


def xml_text(text: str, files: dict[str, str]) -> tuple[str, list[str], list[str]]:
    """Upstream's chapter as plain text, and its emphasis and code phrases.

    Args:
        text: the chapter's XML.
        files: the code entities.

    Returns:
        tuple[str, list[str], list[str]]: the text (footnotes moved to the
        end, as the port places them), emphasis phrases, code phrases.
    """
    without_comments: str = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    without_index: str = re.sub(
        r"<indexterm\b.*?</indexterm>",
        "",
        without_comments,
        flags=re.DOTALL,
    )

    def expand(found: re.Match[str]) -> str:
        return files.get(found.group(1), " ")

    expanded: str = re.sub(r"FIXME[aA][mM][pP]([A-Za-z0-9.-]+-s);", expand, without_index)
    named: str = re.sub(
        r"FIXME[aA][mM][pP](lt|gt|amp|percent|copy);",
        lambda found: {"lt": "\x01", "gt": "\x02", "amp": "\x03"}.get(
            found.group(1),
            NAMED[found.group(1)],
        ),
        expanded,
    )
    registers: str = re.sub(r"FIXME[aA][mM][pP]([a-z]+)(-indexed)?;", r"%\1", named)
    footnotes: list[str] = re.findall(r"<footnote\b.*?</footnote>", registers, re.DOTALL)
    body: str = re.sub(r"<footnote\b.*?</footnote>", " ", registers, flags=re.DOTALL)
    joined: str = body + " " + " ".join(footnotes)

    def phrases(tags: str) -> list[str]:
        return [
            " ".join(tokens(plain(found)))
            for found in re.findall(rf"<(?:{tags})\b[^>]*>(.*?)</(?:{tags})>", joined, re.DOTALL)
        ]

    def plain(fragment: str) -> str:
        without_tags: str = re.sub(r"<[^>]+>", " ", fragment)
        angles: str = without_tags.replace("\x01", "<").replace("\x02", ">").replace("\x03", "&")
        return html.unescape(angles)

    return (
        plain(re.sub(r"<xref[^>]*/>", " ", joined)),
        phrases("emphasis|citetitle"),
        phrases("literal|filename|command|function"),
    )


class Page(html.parser.HTMLParser):
    """The text of a Sphinx page's article, and its emphasis and code phrases."""

    def __init__(self) -> None:
        """Start outside the article."""
        super().__init__(convert_charrefs=True)
        self.depth: int = 0
        self.skip: int = 0
        self.parts: list[str] = []
        self.emphasis: list[list[str]] = []
        self.code: list[list[str]] = []
        self.open_emphasis: list[list[str]] = []
        self.open_code: list[list[str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Track the article, skipped spans, and inline formatting.

        Args:
            tag: the tag.
            attrs: its attributes.
        """
        attributes: dict[str, str] = {key: value or "" for key, value in attrs}
        classes: str = attributes.get("class", "")
        if tag == "article":
            self.depth += 1
        if self.depth == 0:
            return
        if self.skip:
            self.skip += 1
            return
        if (
            "headerlink" in classes
            or "linenos" in classes
            or "caption-number" in classes
            or tag in {"script", "style"}
            or (tag == "a" and "fn-backref" in classes)
            or (tag == "span" and "fn-bracket" in classes)
        ):
            self.skip = 1
            return
        if tag in {"em", "cite"}:
            self.open_emphasis.append([])
        if tag == "code" and "literal" in classes and "highlight" not in classes:
            self.open_code.append([])
        self.parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        """Close what handle_starttag opened.

        Args:
            tag: the tag.
        """
        if self.depth == 0:
            return
        if self.skip:
            self.skip -= 1
            return
        if tag == "article":
            self.depth -= 1
        if tag in {"em", "cite"} and self.open_emphasis:
            self.emphasis.append(self.open_emphasis.pop())
        if tag == "code" and self.open_code:
            self.code.append(self.open_code.pop())
        self.parts.append(" ")

    def handle_data(self, data: str) -> None:
        """Collect text inside the article.

        Args:
            data: the text.
        """
        if self.depth == 0 or self.skip:
            return
        self.parts.append(data)
        for phrase in self.open_emphasis:
            phrase.append(data)
        for phrase in self.open_code:
            phrase.append(data)


def main() -> None:
    """Compare every page and write the reports."""
    html_directory: pathlib.Path = pathlib.Path(sys.argv[1])
    files: dict[str, str] = entity_files()
    DATA.mkdir(parents=True, exist_ok=True)
    for upstream_name, port_name in PAIRS:
        page_path: pathlib.Path = html_directory / port_name.replace(".rst", ".html")
        if not page_path.is_file():
            continue
        text, emphasis, code = xml_text((UPSTREAM / upstream_name).read_text(errors="replace"), files)
        page: Page = Page()
        page.feed(page_path.read_text())
        old: list[str] = tokens(text)
        new: list[str] = tokens("".join(page.parts))
        matcher: difflib.SequenceMatcher[str] = difflib.SequenceMatcher(None, old, new, autojunk=False)
        report: list[str] = []
        for tag, old_first, old_end, new_first, new_end in matcher.get_opcodes():
            if tag == "equal":
                continue
            inserted: list[str] = new[new_first:new_end]
            if tag == "insert" and all(re.fullmatch(r"\d+(\.\d+)*", word) for word in inserted):
                continue
            before: str = " ".join(old[max(old_first - CONTEXT, 0) : old_first])
            report.append(
                f"{tag} after «{before}»\n"
                f"  upstream: {' '.join(old[old_first:old_end])[:400]}\n"
                f"  port:     {' '.join(new[new_first:new_end])[:400]}\n",
            )
        rendered_emphasis: collections.Counter[str] = collections.Counter(
            " ".join(tokens("".join(phrase))) for phrase in page.emphasis
        )
        rendered_code: collections.Counter[str] = collections.Counter(
            " ".join(tokens("".join(phrase))) for phrase in page.code
        )
        lost_emphasis: collections.Counter[str] = collections.Counter(emphasis) - rendered_emphasis
        lost_code: collections.Counter[str] = collections.Counter(code) - rendered_code
        report.append(f"\nemphasis upstream has and the page lacks: {sorted(lost_emphasis.elements())}\n")
        report.append(f"code upstream has and the page lacks: {sorted(lost_code.elements())}\n")
        (DATA / f"{port_name}.txt").write_text("\n".join(report))
        print(
            f"{len(report) - 2:4d} text differences {sum(lost_emphasis.values()):3d} emphasis"
            f" {sum(lost_code.values()):3d} code  {port_name}",
        )


if __name__ == "__main__":
    main()
