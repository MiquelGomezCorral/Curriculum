#!/usr/bin/env bash
# Build one application's PDFs and their upload copies:  applications/build.sh voltrac
set -euo pipefail
cd "$(dirname "$0")/${1:?usage: applications/build.sh <application folder>}"

for doc in cv_en:Miquel_Gomez_Corral_CV cover_letter:Miquel_Gomez_Corral_Cover_Letter; do
    tex=${doc%%:*}
    upload=${doc##*:}
    [ -f "$tex.tex" ] || continue

    for pass in 1 2; do  # twice, so links and page references settle
        lualatex -interaction=nonstopmode -halt-on-error "$tex.tex" > "$tex.build.log" || {
            tail -25 "$tex.build.log"
            exit 1
        }
    done
    rm -f "$tex.aux" "$tex.out" "$tex.log" "$tex.build.log"

    cp "$tex.pdf" "$upload.pdf"
    echo "$PWD/$upload.pdf: $(pdfinfo "$upload.pdf" | awk '/^Pages/ {print $2}') page(s)"
done
