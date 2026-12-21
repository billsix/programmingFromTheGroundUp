# Release on a tag: push the image and attach the book to a GitHub Release

**Status:** in progress (go-ahead William Emerison Six <billsix@gmail.com>, 2026-12-21)

**Priority:** 3

**Difficulty:** 4

## BLUF

Pushing a version tag (`v*`) to GitHub runs a workflow that builds the project image,
pushes it to the GitHub container registry (`ghcr.io`), builds the book as PDF, EPUB and
HTML, and attaches all three to a GitHub Release for that tag. Done means the workflow,
the `make` targets it calls, and a local run of those targets that produces the three
files; the first real run is the maintainer's tag push.

## Context

- The model is github.com/billsix/Programming3DComputerGraphics: `.github/workflows/
  release.yml` is a thin wrapper over `make release-artifacts` and `make image-push`; only
  the registry login and creating the Release are YAML. Its own release run is
  unverified (its `tasks/github-actions-release-ci.md` is still in progress), so this
  repository's tag push is the first test of the pattern here.
- What stands in the way today: the `html`/`pdf`/`epub` targets run `podman run -it` (no
  terminal on a runner: `tasks/remove-tty-flag-from-batch-make-targets.md`), and their
  entrypoints call `docs/Makefile`, whose every target first runs an interactive
  `aspell check` (it would hang). The image also bakes no source, and its `ENTRYPOINT`
  names a `/entrypoint.sh` that is only ever mounted, so a pulled image cannot run.
- This repository has no `github` remote in this checkout; the registry path uses the
  GitHub owner `billsix` (the workflow passes `github.repository_owner`).

## Plan

1. Drop `-it` from the batch targets (`format`, `html`, `pdf`, `epub`); this completes
   `tasks/remove-tty-flag-from-batch-make-targets.md`.
2. The docs entrypoints render the SVGs and call `sphinx-build` directly; the aspell pass
   stays in `docs/Makefile` for interactive use.
3. Bake `src/`, `docs/` and the entrypoints into the image (a `.dockerignore` keeps
   `output/`, `dist/` and `.git` out of the build context); the run targets' bind
   mounts still shadow them.
4. `make release-artifacts` (`dist/<name>-<version>.pdf`, `.epub`, `-html.zip`) and
   `make image-push` (`ghcr.io/billsix/programmingfromthegroundup:<version>` and
   `:latest`).
5. `.github/workflows/release.yml` on `v*` tags.
6. Run `make release-artifacts` here; read the three files.
