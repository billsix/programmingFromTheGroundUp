#!/bin/env bash
# Format the C (clang-format) and the tracked Markdown (mdformat). Runs every step and
# fails if any failed. In the container it cds to the repo mount; on the host, run it
# from the repo root.
[ -d /pgu ] && cd /pgu
status=0
# Only src/: upstreamSource/ holds the upstream C, which is never formatted.
find src \( -iname "*.c" -o -iname "*.cpp" -o -iname "*.h" -o -iname "*.hpp" \) -print0 \
    | xargs -0 clang-format -i || status=1
bash entrypoint/format-markdown.sh || status=1
exit $status
