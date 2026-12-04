import os
from dotenv import load_dotenv

load_dotenv()


def get_secret(key, default=None):

    # First check environment variables and .env
    value = os.getenv(key)

    if value:
        return value

    # Then check Streamlit Cloud secrets
    try:
        import streamlit as st
        return st.secrets.get(key, default)

    except Exception:
        return default


GEMINI_API_KEY = get_secret("GEMINI_API_KEY")

GEMINI_MODEL = get_secret(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)


def validate_config():

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. "
            "Configure GEMINI_API_KEY in your .env "
            "or Streamlit Secrets."
        )

    return True