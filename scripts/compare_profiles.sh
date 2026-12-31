#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 3 ]]; then
  echo "Uso: $0 /caminho/para/rustudio antes.rsprof depois.rsprof" >&2
  exit 2
fi

RUSTUDIO_BIN="$1"
BEFORE="$2"
AFTER="$3"

for f in "$RUSTUDIO_BIN" "$BEFORE" "$AFTER"; do
  if [[ ! -e "$f" ]]; then
    echo "Não encontrado: $f" >&2
    exit 1
  fi
done

echo "=== Relatório ANTES ==="
"$RUSTUDIO_BIN" --profile-report "$BEFORE" 20 --json > before-report.json
python3 "$(dirname "$0")/analyze_report.py" before-report.json --top 20

echo
echo "=== Relatório DEPOIS ==="
"$RUSTUDIO_BIN" --profile-report "$AFTER" 20 --json > after-report.json
python3 "$(dirname "$0")/analyze_report.py" after-report.json --top 20

echo
echo "=== Diff oficial Rustudio ==="
"$RUSTUDIO_BIN" --profile-diff "$BEFORE" "$AFTER" 20
