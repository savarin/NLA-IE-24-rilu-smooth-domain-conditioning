#!/usr/bin/env bash
# Run Lean's Comparator on a configuration (default: comparator.json).
# Comparator sandboxes the Solution's build with bubblewrap, which exists only on Linux.
# On a trusted local checkout elsewhere, set LOCAL=1 to run it without the sandbox.
set -euo pipefail
cd "$(dirname "$0")/.."

if (( $# > 1 )); then
  echo "Usage: $0 [comparator-config.json]" >&2
  exit 2
fi

config=${1:-comparator.json}
if [[ "${LOCAL:-0}" == 1 ]]; then
  exec lake comparator --config "$config" --inadvisably-no-sandbox
fi
exec lake comparator --config "$config"
