#!/usr/bin/env bash
# Check week files before they are pushed. Uses the app's own validator (src/app.js), so it passes here exactly when
# the phone will accept the file. Needs Node only. Takes about a second.
#   bash scripts/check-week.sh                      # every weeks/*.json
#   bash scripts/check-week.sh weeks/2026-11-30.json
# Exit code 0 = every file is valid; 1 = at least one is not (the phone would ignore it and keep the last good plan).
set -euo pipefail
cd "$(dirname "$0")/.."
command -v node >/dev/null || { echo "check-week needs Node (https://nodejs.org)"; exit 2; }
exec node scripts/check-week.js "$@"
