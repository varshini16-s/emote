# app.py — Main Streamlit entry point

import re
import pandas as pd
import streamlit as st

from ui import inject_styles, render_header, render_emotion_badge, render_suggestion
from api import chat_with_openrouter

st.set_page_config(page_title="Emote — You're safe here", layout="centered", page_icon="🌿")

inject_styles()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "emotion_history" not in st.session_state:
    st.session_state.emotion_history = []
if "last_emotion" not in st.session_state:
    st.session_state.last_emotion = None

render_header()

for msg in st.session_state.messages:
    role = msg["role"]
    content = re.sub(r"EMOTION:\s*\w+", "", msg["content"], flags=re.IGNORECASE).strip()
    with st.chat_message(role):
        st.write(content)

if st.session_state.last_emotion:
    render_emotion_badge(st.session_state.last_emotion)
    render_suggestion(st.session_state.last_emotion)

if len(st.session_state.emotion_history) > 1:
    with st.expander("🌿  your emotional journey so far"):
        df = pd.DataFrame(st.session_state.emotion_history, columns=["Emotion"])
        st.bar_chart(df["Emotion"].value_counts(), color="#a8d5ba")

user_input = st.chat_input("How are you feeling today?")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("listening..."):
            try:
                reply_text, emotion, raw_text = chat_with_openrouter(st.session_state.messages)
                st.write(reply_text)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.stop()

    st.session_state.messages.append({"role": "assistant", "content": raw_text})
    st.session_state.last_emotion = emotion
    if emotion != "neutral":
        st.session_state.emotion_history.append(emotion)

    st.rerun()
