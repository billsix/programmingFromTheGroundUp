# Bring the Dockerfile and Makefile to the container template

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21:
"yes to both on a branch, committed unsigned, use output/release and do the conformance
task")
**Priority:** 3
**Difficulty:** 3

## BLUF

The image and Makefile drifted from the maintainer's container template (the
`ai-coding-conventions.personal.template.md` spec shipped with
github.com/billsix/runClaudeInContainer). Done means: release files land in
`output/release/` instead of `dist/`, the repo is mounted whole with a `shell-exec`
target, Markdown is formatted with the shared mdformat setup, the image is on Fedora 45
without `--skip-unavailable` hiding a missing package, and the book still builds with no
Sphinx warning.

## Context

Found 2026-12-21 while the first `v0.0.1` release run
(`tasks/archive/2026/12/21/release-on-tag.md`) was in flight. The template says a book
project's built files go in the mounted `output/<proj>/`; it says nothing of release
files. Of the two release pipelines, github.com/billsix/Programming3DComputerGraphics
uses `dist/` and impo uses `output/`; the maintainer chose `output/release/`.

## Plan

1. Release files to `output/release/` (`Makefile`, `.github/workflows/release.yml`,
   `.gitignore`, `.dockerignore`, README, `CLAUDE.md`).
2. Mount the repo whole at `/pgu` (`REPO_MOUNT`), add `PODMAN_RUN_FLAGS`,
   `SHELL_RUN_FLAGS`, `shell-exec`; `shell.sh` to the template shape (`set -e`,
   `exec bash "$@"`); drop the leftover `exec bash` from `html.sh`/`epub.sh`; touch
   `.nojekyll` in the HTML output.
3. mdformat: copy `install-mdformat.sh`, `mdformat-requirements.txt`,
   `format-markdown.sh`, `.mdformat.toml`, `.mdformat-exclude` from
   runClaudeInContainer; `format.sh` runs it; upstream-authored Markdown excluded.
4. `FROM fedora:45`, drop `--skip-unavailable`; rebuild the image and run
   `make release-artifacts` with no terminal.

## Open questions

None.
