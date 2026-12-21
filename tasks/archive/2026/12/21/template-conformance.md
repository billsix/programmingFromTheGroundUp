# Bring the Dockerfile and Makefile to the container template

**Completed:** 2026-12-21, on branch `template-conformance` (go-ahead William Emerison
Six <billsix@gmail.com>, 2026-12-21: "yes to both on a branch, committed unsigned, use
output/release and do the conformance task").

The image and Makefile were checked against the maintainer's container template (the
`ai-coding-conventions.personal.template.md` spec shipped with
github.com/billsix/runClaudeInContainer) while the first `v0.0.1` release run
(`tasks/archive/2026/12/21/release-on-tag.md`) was in flight; that run passed every
step.

## What was done

- **Release files in `output/release/`, not `dist/`.** The template puts a book
  project's built files in the mounted `output/<proj>/` and says nothing of release
  files; of the two release pipelines, github.com/billsix/Programming3DComputerGraphics
  used `dist/` and impo `output/`. The maintainer chose `output/release/`, so one
  gitignored folder holds every artifact (`Makefile` `RELEASE_DIR`, `release.yml`'s
  `files:`, `.gitignore`, `.dockerignore`, README, `CLAUDE.md`). The README also says to
  push a tag on its own: the first `v0.0.1` push started no run, most likely because
  GitHub creates no event for any tag when one push sends more than three tags (the repo
  carries seven upstream tags); pushed alone, it ran.
- **Whole-repo mount and `shell-exec`.** The run targets mounted only `docs/` and
  `src/`; now the repo is mounted at `/pgu` (`REPO_MOUNT`) over the image's baked copy.
  `shell` and `shell-exec` share `SHELL_RUN_FLAGS`; every run takes `PODMAN_RUN_FLAGS`
  (cgroups off when `NESTED_PODMAN=1`); `shell.sh` is `set -e` + `exec bash "$@"` and
  still starts the interactive shell in `/pgu/src` (deliberate: the examples are where
  the reader works). The exit hook `cd`s to `/pgu` before formatting. `html.sh` touches
  `.nojekyll` for GitHub Pages.
- **mdformat.** Byte-identical copies of `install-mdformat.sh`,
  `mdformat-requirements.txt`, `format-markdown.sh`, `.mdformat.toml` and
  `.mdformat-exclude` from runClaudeInContainer; the Dockerfile installs it with one
  bind-mounted `RUN`. `format.sh` runs clang-format and mdformat, failing if either did.
  No tracked Markdown is upstream-authored, so nothing was excluded; the first pass
  reflowed 17 files in its own commit.
- **Fedora 45, no `--skip-unavailable`.** Every package resolved on 45.

## Corrections to the review

- The review said `html.sh` and `epub.sh` still ended in `cd /pgu/src; exec bash`.
  Wrong: that was `shell.sh`'s text read as the end of `html.sh`; neither book script
  had it, so nothing changed there.
- The whole-repo mount made `format.sh`'s `find .` reach `upstreamSource/`, which holds
  the upstream C (`Hello-World.c`, `ramen.c`, the `zh` translations); clang-format is
  kept to `src/`, since upstream code is never formatted.

## Verification

Nested, no terminal: `make shell-exec CMD='pwd; ls'` ran from `/pgu` with the whole
tree; `make html` built with no Sphinx warning and wrote `.nojekyll`; `format.sh` ran
both steps. On the Fedora 45 image,
`make release-artifacts RELEASE_VERSION=v0.0.0-localtest < /dev/null` wrote the PDF
(0.89 MB), EPUB and HTML zip to `output/release/`. Warnings in that run: pdfTeX
"referenced but does not exist" lines from the early LaTeX passes (the final `.log` has
none); one EPUB warning for a stale `.buildinfo.bak` left in `docs/build/` by the Fedora
44 build (a CI checkout has none); and LaTeX's "requested release 2026/06/01 … only
2025-11-01 is available", because Fedora 45's `array.sty` (2026/01/25) is newer than its
LaTeX kernel. The PDF builds regardless.

Not run: the release workflow on Fedora 45 (the next tag runs it).
