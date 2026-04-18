# api.py — OpenRouter API call and emotion parsing

import re
import requests
import streamlit as st
from config import OPENROUTER_URL, MODEL, SYSTEM_PROMPT, EMOTION_STYLE


def chat_with_openrouter(conversation_history: list) -> tuple[str, str, str]:
    """
    Send conversation history to OpenRouter and return:
      - reply_text   : the clean reply to show the user
      - emotion      : detected emotion string (e.g. 'joy')
      - raw_text     : full response including EMOTION tag (stored in history)
    """
    headers = {
        "Authorization": f"Bearer {st.secrets['OPENROUTER_API_KEY']}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL,
        "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history,
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
    response.raise_for_status()

    raw_text = response.json()["choices"][0]["message"]["content"]

    emotion_match = re.search(r"EMOTION:\s*(\w+)", raw_text, re.IGNORECASE)
    detected_emotion = emotion_match.group(1).lower() if emotion_match else "neutral"

    # Fallback if model returns an unrecognised emotion
    if detected_emotion not in EMOTION_STYLE:
        detected_emotion = "neutral"

    reply_text = re.sub(r"EMOTION:\s*\w+", "", raw_text, flags=re.IGNORECASE).strip()

    return reply_text, detected_emotion, raw_text
