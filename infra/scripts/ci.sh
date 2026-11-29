#!/usr/bin/env bash
set -euo pipefail
ROOT="${CI_PROJECT_DIR:-$(git rev-parse --show-toplevel)}"
cd "$ROOT"
"$ROOT/infra/scripts/ci/validate-repo.sh" --root "$ROOT"
"$ROOT/infra/scripts/ci/check-size.sh" --root "$ROOT"
python3 scripts/validate.py --root .
if command -v mvn >/dev/null 2>&1; then
  mvn -q test
else
  echo "maven unavailable; structural validation only"
fi
if command -v gradle >/dev/null 2>&1; then
  gradle -q test
else
  echo "gradle unavailable; structural validation only"
fi
for f in infra/scripts/*.sh; do bash -n "$f"; done
echo "kotlin checks ok"
