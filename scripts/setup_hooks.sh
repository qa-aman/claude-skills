#!/bin/sh
# One-time setup after cloning: a local .venv with PyYAML for the check, and the pre-commit hook.
set -e
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install --quiet pyyaml
git config core.hooksPath .githooks
chmod +x .githooks/pre-commit
echo "Pre-commit check installed. Test it with: .venv/bin/python scripts/check_repo.py"
