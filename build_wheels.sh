#!/bin/bash
set -e
rm -rf dist
python -m build --wheel --outdir dist/