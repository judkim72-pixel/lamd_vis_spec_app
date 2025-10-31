
# LAMD Left Panel — Visualization Spec (Streamlit)

A single-page Streamlit app that renders the full Visualization Spec (IA/Flow-related specs) for the LAMD Left Graphic Panel (FHD 1920×1080).

## Run locally
```bash
pip install -r requirements.txt
streamlit run lamd_vis_spec_app.py
```

## Deploy on Streamlit Community Cloud
1. Push `lamd_vis_spec_app.py` and `requirements.txt` to a GitHub repo.
2. In Streamlit Cloud, create an app pointing to `lamd_vis_spec_app.py` on `main`.
3. The app will render all sections with long-scroll layout.
