# Release on a tag: push the image and attach the book to a GitHub Release

**Completed:** 2026-12-21, on branch `release-on-tag` (go-ahead William Emerison Six
<billsix@gmail.com>, 2026-12-21). The first real run is the maintainer's tag push.

Pushing a `v*` tag to GitHub runs `.github/workflows/release.yml`: it builds the book
(PDF, EPUB, HTML), pushes the image to `ghcr.io/billsix/programmingfromthegroundup`
(`:<tag>` and `:latest`), and attaches the PDF, EPUB and zipped HTML to a GitHub
Release.

## What was done

- **Workflow as a thin wrapper over `make`**, after
  github.com/billsix/Programming3DComputerGraphics's `release.yml`:
  `make release-artifacts` and `make image-push` do the work; the YAML holds only a disk
  clean-up, the `podman login` to ghcr.io with `GITHUB_TOKEN`, and
  `softprops/action-gh-release`. The image path takes the owner from
  `github.repository_owner`; the Makefile's default is `ghcr.io/billsix/...` (this
  checkout has no `github` remote, so the repository's own name was not needed).
- **Book builds that need no terminal:** `entrypoint/build-book.sh` renders the SVG
  figures and calls `sphinx-build -M`; `html.sh`, `pdf.sh`, `epub.sh` and
  `entrypoint.sh` call it. `docs/Makefile` (aspell first, interactive) is left for hand
  use. The batch targets lost `-it`
  (`tasks/archive/2026/12/21/remove-tty-flag-from-batch-make-targets.md`).
- **`CONTAINER_CMD`** picks podman, else docker.
- **The image bakes `src/`, `docs/` and the entrypoints** (the `ENTRYPOINT`'s
  `/entrypoint.sh` had only ever been mounted, so a pulled image could not start); the
  run targets' bind mounts shadow them. `.dockerignore` keeps `.git`, `output/`,
  `dist/`, `tasks/` and `upstreamSource/` out of the build context.
- `.gitignore`: `dist/`, `output/`, `docs/build/`, and the PNGs rendered from SVGs.
- README "Release" section; `CLAUDE.md` build notes.

## Verification

`make release-artifacts RELEASE_VERSION=v0.0.0-localtest < /dev/null` (nested, no
terminal) rebuilt the image and wrote `dist/` with the PDF (0.87 MB), EPUB (0.84 MB) and
HTML zip (1.2 MB, 102 files with `html/index.html`); Sphinx printed no warning.
`make format < /dev/null | cat` ran. The pulled-image layout was checked by running the
new image with no mount (`/pgu/src`, `/entrypoint.sh` and `build-book.sh` present).

Not verified here, only on a real tag: the runner's podman with
`RUN --mount=type=cache`, the ghcr.io login and push (the package's first push creates
it private; make it public in the package settings if wanted), and the Release step.
