# MMAE 450 Streamlit Heat App Starter

This repository contains a simple Streamlit app for the 1D transient heat equation using the FTCS method.

## Files
- `streamlit_heat_app.py` — the app entrypoint
- `requirements.txt` — Python packages for deployment

## Run locally
```bash
pip install -r requirements.txt
streamlit run streamlit_heat_app.py
```

## Deploy in Streamlit Community Cloud
1. Put these files in a public GitHub repository.
2. In Streamlit Community Cloud, choose **Create app**.
3. Select your repository and choose `streamlit_heat_app.py` as the entrypoint.
4. Deploy.

## Suggested student edits
- Change the title.
- Add a new initial condition.
- Change default parameter values.
- Add an insulated boundary condition.
