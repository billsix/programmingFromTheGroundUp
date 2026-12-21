#!/bin/env bash

# build the HTML
/usr/local/bin/build-book.sh html || exit 1

# copy the output to the host OS
mkdir -p /output/pgu/html/
cp -r /pgu/docs/build/html/* /output/pgu/html/
