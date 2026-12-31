#!/bin/bash

set -e

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

cd "$PROJECT_DIR"

echo "Starting Linux Health Monitoring..."

"$PROJECT_DIR/venv/bin/python" src/main.py

echo "Monitoring finished successfully."
