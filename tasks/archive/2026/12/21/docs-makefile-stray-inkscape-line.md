# `docs/Makefile` runs a stray `inkscape inkscape ndcSpace.svg` line

**Completed:** 2026-12-21, on branch `sphinx-port-review-2026-12-21` (go-ahead William
Emerison Six <billsix@gmail.com>, 2026-12-21).

**Source:** `tasks/sphinx-port-review.md`, finding 5; first noted, unlocated, in
`tasks/archive/2026/05/24/SESSION_NOTES.md` ("Still open" 1).

Every Sphinx target in `docs/Makefile` ran
`inkscape inkscape ndcSpace.svg --export-filename=inkscape ndcSpace.spng`, added with
the other SVG conversions in `81fafdf` (2025-09-03). No `ndcSpace.svg` exists in this
book (`docs/source/_static/` has none, and no page uses it); the line came from another
project's Makefile. It never stopped a build (the May notes saw it fail without
failing the build). The line was removed.
