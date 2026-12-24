# Release the book by date

**Status:** blocked (approved by the maintainer on 2026-12-24, to start "once impo's
next release publishes every book"; no question is open)

**Blocked on:** a release of github.com/billsix/impo with all 216 files (three for each
of 72 books). `v2026.12.23` has 213.

**Recheck:** the command in impo's `tasks/check-the-first-release-on-github.md`: its
latest release lists `elementary-differential-equations.pdf`. Then start.

**Priority:** 3

**Difficulty:** 2

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

The next release is named for its day, `vYYYY.MM.DD`, instead of `v0.0.2`, and the book
itself shows that date. Done means `make release-artifacts` with such a version makes
the three files, the date is on the title page and in the EPUB, and `README.md` has the
command.

## Context (read first)

- The rule, and which projects it covers: github.com/billsix/runClaudeInContainer
  `tasks/date-versions-for-published-documents.md` (or its
  `tasks/reference/versioning-and-changelogs.md`, when that task is done). The model is
  github.com/billsix/impo: `README.md`, "Release every book".
- **Tags so far:** `release-0-5` to `release-1-0`, which are the original book's, and
  `v0.0.1`, this edition's one GitHub Release (2026-12-21). `v2026...` is higher than
  `v0.0.1`, so GitHub's "latest" stays right. Old tags are not changed.
- **`.github/workflows/release.yml`** runs on any `v*` tag and passes the tag as
  `RELEASE_VERSION` to `make release-artifacts` and `make image-push`, so the file names
  and the image's tag on ghcr.io follow by themselves.
- **`docs/source/conf.py` has `release = '0.0.1'` written in it.** That is what the PDF
  and the EPUB show, and nothing connects it to the tag.

## Plan

1. `docs/source/conf.py`: take `release` from an environment variable, with today's date
   when it is not set. It must never be empty (EPUB 3 needs it).
2. `Makefile`: pass `RELEASE_VERSION` without its `v` into the container for the HTML,
   PDF and EPUB builds; when it is not a dated version (its default is `git describe`),
   pass nothing.
3. `README.md`, "Release": the command, and the example names:
   `tag=v$(date +%Y.%m.%d); git tag "$tag" && git push github "$tag"`, after pushing the
   commit. A second release on one day adds `.1`. The comments in `Makefile` and
   `release.yml` have `v0.0.1` in them too.
4. Check: `make release-artifacts RELEASE_VERSION=v<today>`, then the date in the PDF's
   title page, the HTML and the EPUB's metadata.
5. The maintainer tags. Then read the run:
   https://api.github.com/repos/billsix/programmingFromTheGroundUp/actions/runs

`ubuntu-latest` on GitHub is Ubuntu 26.04 since the last release. It refuses Ghostscript
(`/usr/bin/gs`) files outside `/home`, `/mnt`, `/media` and `/tmp`, inside containers
too. A search on 2026-12-24 found no use of it in this repository.

## Open questions

None.
