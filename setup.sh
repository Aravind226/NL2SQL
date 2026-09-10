#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=== Creating .env ==="
python3 "$SCRIPT_DIR/ai/setup_env.py"

echo ""
echo "=== Creating database tables ==="
python3 "$SCRIPT_DIR/ai/setupdb.py"

echo ""
echo "Done. Edit .env if needed, then run: python3 ai/main.py"
