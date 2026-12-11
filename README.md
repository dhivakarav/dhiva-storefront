# Dhiva Storefront

A static storefront landing page for **Dhiva**, deployed on Streamlit Community Cloud.

## Live app

Deployed via Streamlit Community Cloud from `streamlit_app.py`.

## What's in here

| File | Purpose |
|------|---------|
| `index.html` | The full storefront landing page (HTML/CSS/JS). |
| `dhiva-logo.svg` | The Dhiva wordmark used in place of the original brand logo. |
| `streamlit_app.py` | Streamlit wrapper that renders `index.html` inside the app. |
| `requirements.txt` | Python dependency (`streamlit`) for Streamlit Cloud. |
| `rebrand.py` | Helper script used to swap brand text to "Dhiva". |

## Run locally

### As a plain static site
```bash
python3 -m http.server 8800
# then open http://localhost:8800/index.html
```

### As the Streamlit app
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy on Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. **Deploy an app** → set the GitHub URL to:
   `https://github.com/dhivakarav/dhiva-storefront/blob/main/streamlit_app.py`
3. Click **Deploy**. Every push to `main` redeploys automatically.

## Notes

- The page loads some images, fonts, and CSS from an external CDN, so an internet
  connection is required for it to render fully.
- This is a personal demo / learning project.
