#!/usr/bin/env bash
set -e

echo "Checking Python import for streamlit..."
python - <<'PY'
try:
    import streamlit
    print('streamlit import OK:', streamlit.__version__)
except Exception as e:
    print('streamlit import FAILED:', e)
    exit(2)
PY

if command -v nvidia-smi >/dev/null 2>&1; then
    echo "nvidia-smi is available"
else
    echo "nvidia-smi not found (expected on non-NVIDIA machines)"
fi
