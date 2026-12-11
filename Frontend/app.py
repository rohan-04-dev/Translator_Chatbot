
import streamlit as st

from services.languages import (
    get_supported_languages,
    get_language_names
)

from services.api_client import translate_text

st.set_page_config(
    page_title="Language Translator Chatbot",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Language Translator Chatbot")
st.write("Translate your text into 100+ languages easily.")
st.divider()

supported_languages = get_supported_languages()
language_names = get_language_names()
source_language_names = ["Auto Detect"] + language_names

if "source_language" not in st.session_state:
    st.session_state.source_language = "Auto Detect"

if "target_language" not in st.session_state:
    st.session_state.target_language = "Hindi"

if "input_text" not in st.session_state:
    st.session_state.input_text = ""

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "detected_language" not in st.session_state:
    st.session_state.detected_language = ""

def swap_languages():
    source = st.session_state.source_language
    target = st.session_state.target_language

    st.session_state.source_language = target
    st.session_state.target_language = source
    st.session_state.translated_text = ""
    st.session_state.detected_language = ""

def clear_text():
    st.session_state.input_text = ""
    st.session_state.translated_text = ""
    st.session_state.detected_language = ""

st.subheader("Select Languages")

col1, col2, col3 = st.columns([5, 1, 5])

with col1:
    st.selectbox(
        "From Language",
        source_language_names,
        key="source_language"
    )

with col2:
    st.write("")
    st.button(
        "⇄ Swap",
        on_click=swap_languages,
        disabled=st.session_state.source_language == "Auto Detect",
        use_container_width=True
    )

with col3:
    st.selectbox(
        "To Language",
        language_names,
        key="target_language"
    )

st.subheader("Enter Your Text")

input_text = st.text_area(
    "Source Text",
    placeholder="Type or paste your text here...",
    height=180,
    key="input_text",
    label_visibility="collapsed"
)

col1, col2 = st.columns([1, 5])

with col1:
    translate_clicked = st.button(
        "🌐 Translate",
        type="primary",
        use_container_width=True
    )

with col2:
    st.button("Clear", on_click=clear_text)

if translate_clicked:

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif (
        st.session_state.source_language
        == st.session_state.target_language
    ):
        st.warning("Please select different languages.")

    else:
        source_code = (
            "auto"
            if st.session_state.source_language == "Auto Detect"
            else supported_languages[st.session_state.source_language]
        )

        target_code = supported_languages[
            st.session_state.target_language
        ]

        try:
            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    source_code,
                    target_code
                )

                st.session_state.translated_text = result[
                    "translated_text"
                ]

                st.session_state.detected_language = result[
                    "source_language"
                ]

        except Exception as error:
            st.error(str(error))

st.divider()

st.subheader("Translated Text")

if st.session_state.translated_text:

    st.text_area(
        "Translation Output",
        value=st.session_state.translated_text,
        height=150,
        disabled=True
    )

    st.caption(
        f"Detected source language: "
        f"{st.session_state.detected_language}"
    )

    st.code(
        st.session_state.translated_text,
        language=None
    )

else:
    st.text_area(
        "Translation Output",
        value="Your translated text will appear here...",
        height=150,
        disabled=True
    )

st.divider()

st.caption(
    "Language Translator Chatbot | Built with Python, Streamlit and FastAPI"
)
