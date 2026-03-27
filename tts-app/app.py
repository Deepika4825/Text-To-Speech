import streamlit as st
import io
from gtts import gTTS

st.set_page_config(page_title="Text-to-Speech", page_icon="🔊")
st.title("🔊 Text-to-Speech App")
st.caption("Powered by Google Text-to-Speech")

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Arabic": "ar",
    "Tamil": "ta",
    "Telugu": "te",
}

SPEEDS = {"Normal": False, "Slow": True}

with st.sidebar:
    st.header("Settings")
    lang_label = st.selectbox("Language", list(LANGUAGES.keys()))
    speed_label = st.radio("Speed", list(SPEEDS.keys()))

text_input = st.text_area(
    "Enter text to convert",
    placeholder="Type anything here and click Generate Speech...",
    height=160,
)

if st.button("🎙️ Generate Speech", type="primary", disabled=not text_input.strip()):
    with st.spinner("Generating..."):
        try:
            tts = gTTS(
                text=text_input.strip(),
                lang=LANGUAGES[lang_label],
                slow=SPEEDS[speed_label],
            )
            buf = io.BytesIO()
            tts.write_to_fp(buf)
            buf.seek(0)
            audio_bytes = buf.read()

            st.success("Done!")
            st.audio(audio_bytes, format="audio/mp3")
            st.download_button(
                label="⬇️ Download audio (.mp3)",
                data=audio_bytes,
                file_name="speech_output.mp3",
                mime="audio/mpeg",
            )
        except Exception as e:
            st.error(f"Error: {e}")
