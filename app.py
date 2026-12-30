"""A simple AI chatbot built with Streamlit and the Groq API."""
import os

import streamlit as st
from dotenv import load_dotenv
from groq import APIError, AuthenticationError, Groq, RateLimitError

MODEL = "openai/gpt-oss-120b"
SYSTEM_PROMPT = "You are a helpful assistant. Explain things in simple English."
MAX_HISTORY = 10  # send only recent messages, to save free-tier tokens


def get_api_key():
    """Read the key from .env (your computer) or Streamlit secrets (cloud)."""
    load_dotenv()
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        return None


st.set_page_config(page_title="AI Chatbot", page_icon="💬")
st.title("AI Chatbot")

api_key = get_api_key()
if not api_key:
    st.error("GROQ_API_KEY is missing. Add it to your .env file or Streamlit secrets.")
    st.stop()

client = Groq(api_key=api_key)

# Session state keeps the chat while the page reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear chat"):
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your message")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            stream = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "system", "content": SYSTEM_PROMPT}]
                + st.session_state.messages[-MAX_HISTORY:],
                stream=True,
            )
            # Show the answer piece by piece as it arrives
            reply = st.write_stream(
                chunk.choices[0].delta.content or ""
                for chunk in stream
                if chunk.choices
            )
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except AuthenticationError:
            st.error("Your API key was rejected. Check that you copied it correctly.")
        except RateLimitError:
            st.error("You reached the Groq usage limit. Wait and try again.")
        except APIError as error:
            st.error(f"Groq could not answer: {error}")
