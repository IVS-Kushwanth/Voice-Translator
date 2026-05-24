import streamlit as st
import pyperclip

from gtts import gTTS
from translator import translate_text

# Page configuration
st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translator")

# Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Telugu": "te"
}

# Sidebar
with st.sidebar:

    st.header("About")

    st.write("""
    This app translates text using:
    - Google Translation
    - Streamlit
    - Python
    """)

# Input text
text = st.text_area(
    "Enter text to translate"
)

# Language selection
source_language = st.selectbox(
    "Source Language",
    list(languages.keys())
)

target_language = st.selectbox(
    "Target Language",
    list(languages.keys())
)

# Translate button
if st.button("Translate"):

    if text.strip() == "":

        st.warning("Please enter text.")

    else:

        translated_text = translate_text(
            text,
            languages[source_language],
            languages[target_language]
        )

        st.subheader("Translated Text")

        st.success(translated_text)

        # Copy button
        if st.button("Copy Translation"):

            pyperclip.copy(translated_text)

            st.info("Copied to clipboard!")

        # Text-to-Speech
        tts = gTTS(translated_text)

        tts.save("translated.mp3")

        audio_file = open("translated.mp3", "rb")

        st.audio(audio_file.read())