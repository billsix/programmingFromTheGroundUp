#!/bin/bash
# Build HTML and PDF without the Makefile's interactive aspell step (docs/Makefile
# runs aspell before every target).  Run from the repo root:
#   podman run --rm --entrypoint /bin/bash -v ./docs:/pgu/docs:Z -v ./src:/pgu/src:Z \
#     -v ./output/:/output/:Z -v ./tasks/adhoc/sphinx-port-review/build_check.sh:/build_check.sh:Z \
#     programmingfromthegroundup /build_check.sh
# The HTML and PDF land in output/check/.
cd /pgu/docs || exit 1
for s in bigendian littleendian mailbox memorypages memory registerdescription; do
  inkscape source/_static/$s.svg --export-filename=source/_static/$s.png >/dev/null 2>&1
done
rm -rf /tmp/build
sphinx-build -b html source /tmp/build/html > /tmp/html.log 2>&1; echo "html exit=$?"
grep -E "WARNING|ERROR" /tmp/html.log
sphinx-build -b latex source /tmp/build/latex > /tmp/latex.log 2>&1; echo "latex exit=$?"
grep -E "WARNING|ERROR" /tmp/latex.log
cd /tmp/build/latex && make all-pdf > /tmp/pdf.log 2>&1; echo "pdf exit=$?"
grep -E "^!|LaTeX Warning|Missing character" /tmp/pdf.log | sort | uniq -c | head -20
mkdir -p /output/check && rm -rf /output/check/* && cp -r /tmp/build/html /output/check/ && cp /tmp/build/latex/*.pdf /output/check/
