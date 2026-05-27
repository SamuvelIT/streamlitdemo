# Hospital Demo (Streamlit)

Demo Streamlit app for a hospital front-desk style workflow:
- Patient registration
- Appointment booking
- Doctor directory
- Dashboard / basic analytics

## Run locally

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Project layout

- `app.py`: entry point + shared initialization
- `pages/`: Streamlit multi-page screens
- `hospital/`: small internal package (models, state store, helpers)
- `assets/`: reserved for CSS/images (we’ll add CSS on your command)

