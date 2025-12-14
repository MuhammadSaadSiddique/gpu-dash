# Implementation Plan: GPU Dashboard (Streamlit)

## Tech Stack

- Language: Python 3.9+
- Framework/UI: Streamlit
- System integration: Python `subprocess` to run `nvidia-smi`
- Runtime: Local machine with NVIDIA GPUs (expected to have `nvidia-smi` available on PATH)

## Libraries

- Required: `streamlit`
- Optional: None for MVP (keep single-file app)

## Project Structure

- `app.py` — Single-file Streamlit application located at the repository root (MVP)
- `requirements.txt` — Pin `streamlit` dependency
- `README.md` — Simple run instructions: `pip install -r requirements.txt` and `streamlit run app.py`

## Implementation Notes

- Keep all app logic in `app.py` per user requirement.
- Use `subprocess.run(['nvidia-smi'], capture_output=True, text=True, check=False)` to capture output and handle exit codes.
- Refresh interval: 5 seconds. Implement using a lightweight Streamlit-friendly approach (e.g., `st_autorefresh` if available; otherwise use a short timeout + `st.experimental_rerun()` pattern).
- Error handling: If `nvidia-smi` is missing or fails, display a clear, friendly error message in the UI.

## Testing

- Manual smoke test: Run `streamlit run app.py` and verify title, code block output, and auto-refresh.
- Optional automated smoke test: small script that checks `python -c "import streamlit"` and optionally `nvidia-smi --help`.

## Notes

- Keep implementation minimal and easy to review. MVP should prioritize functionality over parsing or advanced UI.
- Follow-up enhancements (not required for MVP): parse `nvidia-smi` output into structured metrics, add historical charts, add auth for remote monitoring.
