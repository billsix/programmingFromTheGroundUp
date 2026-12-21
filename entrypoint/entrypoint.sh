#!/bin/env bash

# build the HTML and PDF
/usr/local/bin/build-book.sh html || exit 1
/usr/local/bin/build-book.sh latexpdf || exit 1

# copy the output to the host OS
mkdir -p /output/pgu/
cp -r /pgu/docs/build/html/* /output/pgu/
cp -r /pgu/docs/build/latex/*pdf /output/pgu/
