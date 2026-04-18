#!/usr/bin/env bash
set -e

export MEDBRIDGE_DATA_DIR="${MEDBRIDGE_DATA_DIR:-/data}"
mkdir -p "$MEDBRIDGE_DATA_DIR"

# Launch FastAPI on :8000
cd /app
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 &
API_PID=$!

# Launch Next.js on :3000 (standalone bundle from /app/frontend)
cd /app/frontend
PORT=3000 HOSTNAME=0.0.0.0 NEXT_PUBLIC_API_URL="http://localhost:8000" node server.js &
WEB_PID=$!

trap "kill $API_PID $WEB_PID 2>/dev/null || true" EXIT INT TERM

wait -n $API_PID $WEB_PID
EXIT_CODE=$?
exit $EXIT_CODE
