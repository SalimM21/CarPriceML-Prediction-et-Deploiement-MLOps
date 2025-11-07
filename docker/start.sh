#!/usr/bin/env bash
set -euo pipefail

# Start Uvicorn (FastAPI) in background
# Assure-toi que ton app FastAPI est importable via app.main:app (ou modifie le module ici)
echo "Starting FastAPI (uvicorn)..."
uvicorn app.main:app --host 0.0.0.0 --port ${API_PORT:-8000} --log-level info &

UVICORN_PID=$!

# Give backend a moment to start (optionnel)
sleep 1

# Start Streamlit in foreground (Spaces expects main process to stay foreground)
echo "Starting Streamlit..."
streamlit run frontend/streamlit_app.py --server.port ${STREAMLIT_PORT:-8501} --server.address ${STREAMLIT_HOST:-0.0.0.0}

# If Streamlit exits, kill uvicorn
echo "Streamlit stopped, shutting down backend (uvicorn)"
kill $UVICORN_PID || true
wait $UVICORN_PID || true
