#!/bin/sh
# Build one document at a time. The review PDFs in output/pdf are left untouched.
set -eu
cd "$(dirname "$0")/.."
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1797033600}"
export TZ=UTC
mode=${TEX_MODE:-portable}
case "$mode" in
    portable|native) ;;
    *) printf '%s\n' 'TEX_MODE must be portable or native.' >&2; exit 2 ;;
esac

run_document() {
    if [ -n "${TEX_LOCK:-}" ]; then
        /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12 "$@"
    else
        "$@"
    fi
}

if [ "$#" -eq 0 ]; then
    set -- paper-zh paper-en significance-zh significance-en
fi

for name in "$@"; do
    case "$name" in
        paper-zh|paper-en|significance-zh|significance-en) ;;
        *) printf 'Unknown document %s\n' "$name" >&2; exit 2 ;;
    esac
    if [ "$mode" = native ]; then
        run_document latexmk -interaction=nonstopmode -halt-on-error -file-line-error "tex/$name.tex"
    else
        run_document latexmk -norc -cd -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error -file-line-error "tex/$name.tex"
    fi
    test -s "tex/.aux/$name.pdf"
done
