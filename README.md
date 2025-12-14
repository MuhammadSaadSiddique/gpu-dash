# My AI Rig Monitor

A minimal Streamlit app that displays `nvidia-smi` output and auto-refreshes.

Requirements

```bash
pip install -r requirements.txt
```

Run

```bash
streamlit run app.py
```

Notes

- The app expects `nvidia-smi` to be available on PATH for machines with NVIDIA GPUs.
- The app refreshes the page every 5 seconds to show updated output.
