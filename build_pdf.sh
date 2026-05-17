#!/bin/bash
# Build PDF from Wiki-cn markdown files
# Uses Python WeasyPrint for better image/layout handling

set -e

cd "$(dirname "$0")"
python3 build_pdf.py