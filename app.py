"""
My AI Rig Monitor

Single-file Streamlit app that runs `nvidia-smi` via subprocess,
displays the raw output in a code block, and auto-refreshes every 5 seconds.

Run: pip install -r requirements.txt && streamlit run app.py
"""

from __future__ import annotations

import datetime
import subprocess
import time

import streamlit as st
import streamlit.components.v1 as components

REFRESH_SECONDS = 5

st.set_page_config(page_title="My AI Rig Monitor", layout="wide")
st.title("My AI Rig Monitor")

if "last_output" not in st.session_state:
    st.session_state.last_output = ""
    st.session_state.last_success = None


def run_nvidia_smi() -> tuple[bool, str, str, int]:
    try:
        proc = subprocess.run(["nvidia-smi"], capture_output=True, text=True, check=False)
        return (proc.returncode == 0, proc.stdout or "", proc.stderr or "", proc.returncode)
    except FileNotFoundError as e:
        return (False, "", str(e), -1)
    except Exception as e:
        return (False, "", str(e), -1)


def format_timestamp(ts: float | None) -> str:
    if not ts:
        return "never"
    return datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


container = st.container()
with container:
    success, out, err, rc = run_nvidia_smi()

    if success:
        st.session_state.last_output = out
        st.session_state.last_success = time.time()
        st.code(out, language="text")
        st.caption(f"Last updated: {format_timestamp(st.session_state.last_success)}")
    else:
        # Show error message and fall back to last successful output if available
        if rc == -1 and "No such file or directory" in err:
            st.error("`nvidia-smi` not found on PATH. Is the NVIDIA driver/tooling installed?")
        elif rc == -1:
            st.error(f"Failed to run `nvidia-smi`: {err}")
        else:
            st.error(f"`nvidia-smi` exited with code {rc}. Stderr: {err}")

        if st.session_state.last_output:
            st.markdown("**Last successful output:**")
            st.code(st.session_state.last_output, language="text")
            st.caption(f"Last successful update: {format_timestamp(st.session_state.last_success)}")

# Inject a small JS-based auto-reload so the page refreshes every REFRESH_SECONDS.
# This is a simple, dependency-free approach compatible with Streamlit's single-file requirement.
components.html(f"""
<script>
  // Reload the page after a fixed interval to refresh data
  setTimeout(function() {{ window.location.reload(); }}, {REFRESH_SECONDS * 1000});
</script>
""", height=0)

# Footer note
st.write("Auto-refresh interval: {} seconds".format(REFRESH_SECONDS))


