# Text-to-Speech App (Bark)

Real-time TTS web app using Hugging Face `suno/bark` and Streamlit.

## Setup

```bash
cd tts-app
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Notes

- First run downloads the Bark model (~1.5 GB). It's cached after that.
- GPU is used automatically if available (much faster generation).
- Bark supports special tokens: `[laughter]`, `[sighs]`, `[music]`, `[gasps]`, `♪`
