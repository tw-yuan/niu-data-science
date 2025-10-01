#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: $0 <python_script_number>"
  echo "Example: $0 103  # runs python3 103.py"
  exit 1
fi

SCRIPT="/root/yuan-python/${1}.py"

if [ ! -f "$SCRIPT" ]; then
  echo "Not found: $SCRIPT"
  exit 1
fi

exec python3 "$SCRIPT"