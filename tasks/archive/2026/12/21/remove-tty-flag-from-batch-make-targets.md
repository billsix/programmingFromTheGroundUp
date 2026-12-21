# Remove `-it` from the batch `make` targets that run a container

**Completed:** 2026-12-21, as a prerequisite of
`tasks/archive/2026/12/21/release-on-tag.md` (a CI runner has no terminal), with that
task's go-ahead (William Emerison Six <billsix@gmail.com>, 2026-12-21).

`format`, `html`, `pdf` and `epub` ran `podman run -it`, which fails with no terminal.
They now run without `-it`; `shell` keeps it. The book targets first stopped routing
through `docs/Makefile`, whose interactive `aspell check` would have needed a terminal
anyway (`entrypoint/build-book.sh`). Verified with no terminal on either side:
`make format < /dev/null | cat` and `make release-artifacts < /dev/null` (which runs
`html`, `pdf` and `epub`).
