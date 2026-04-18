# ui.py — Light, calm, emotionally supportive theme

import streamlit as st
from config import EMOTION_STYLE, SUGGESTIONS


def inject_styles():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;500;600&family=Nunito+Sans:ital,wght@0,300;0,400;1,300&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    font-family: 'Nunito', sans-serif !important;
    background: #f0ebf8 !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 100% 60% at 50% -5%, #dceeff 0%, transparent 55%),
        radial-gradient(ellipse 70% 50% at 100% 100%, #e8f5ee 0%, transparent 50%),
        #f0ebf8 !important;
    min-height: 100vh;
}

[data-testid="stHeader"] { background: transparent !important; box-shadow: none !important; }
[data-testid="stSidebar"] { display: none !important; }

.block-container {
    max-width: 720px !important;
    padding: 2.5rem 1.5rem 8rem !important;
}

/* ── Header ── */
.emote-header {
    text-align: center;
    padding: 2rem 0 1rem;
    animation: softFadeDown 0.6s ease both;
}
.emote-logo {
    font-family: 'Nunito', sans-serif;
    font-size: 2.6rem;
    font-weight: 600;
    color: #7b6ea6;
    letter-spacing: -0.02em;
    line-height: 1;
    margin-bottom: 0.35rem;
}
.emote-logo span {
    color: #a8d5ba;
}
.emote-subtitle {
    font-size: 1.05rem;
    font-weight: 400;
    color: #9b8cad;
    letter-spacing: 0.01em;
    margin-bottom: 0.5rem;
}
.emote-tagline {
    font-size: 0.82rem;
    color: #b8aecb;
    font-style: italic;
    letter-spacing: 0.03em;
}

/* ── Divider ── */
.calm-divider {
    height: 1.5px;
    background: linear-gradient(90deg, transparent, #c8b8e8 30%, #a8d5ba 70%, transparent);
    margin: 1.2rem 0 1.8rem;
    border: none;
    border-radius: 2px;
}

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: #ffffff !important;
    border: 1px solid rgba(180,160,220,0.15) !important;
    border-radius: 20px !important;
    padding: 1rem 1.3rem !important;
    margin-bottom: 0.7rem !important;
    box-shadow: 0 2px 12px rgba(140,120,180,0.07) !important;
    animation: bubbleIn 0.35s cubic-bezier(0.34,1.56,0.64,1) both;
    transition: box-shadow 0.2s ease;
}
[data-testid="stChatMessage"]:hover {
    box-shadow: 0 4px 18px rgba(140,120,180,0.12) !important;
}
[data-testid="stChatMessage"]:has([aria-label="user avatar"]) {
    background: linear-gradient(135deg, #e8e4f8 0%, #dceeff 100%) !important;
    border-color: rgba(150,130,210,0.2) !important;
    box-shadow: 0 2px 12px rgba(120,100,200,0.10) !important;
}
[data-testid="stChatMessage"] p {
    color: #4a4060 !important;
    font-size: 0.95rem !important;
    line-height: 1.75 !important;
    font-weight: 400 !important;
}

/* ── Avatars ── */
[data-testid="stChatMessage"] [data-testid="chatAvatarIcon-user"] {
    background: #c5b8e8 !important;
    color: #5a4a80 !important;
}
[data-testid="stChatMessage"] [data-testid="chatAvatarIcon-assistant"] {
    background: #b8dfc9 !important;
    color: #3a6e52 !important;
}

/* ── Emotion badge ── */
.emotion-section {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
    margin: 0.6rem 0 0.4rem 0.2rem;
    animation: softFadeUp 0.4s ease both;
}
.emotion-label-text {
    font-size: 0.72rem;
    font-weight: 600;
    color: #b0a0c8;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}
.emotion-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px 6px 12px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 500;
    border: 1.5px solid;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    cursor: default;
}
.emotion-pill:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}
.emotion-ok {
    font-size: 0.72rem;
    font-style: italic;
    opacity: 0.75;
}

/* ── Suggestion card ── */
.suggestion-card {
    background: linear-gradient(135deg, #f5f2ff 0%, #eef6f1 100%);
    border: 1.5px solid rgba(168,213,186,0.5);
    border-radius: 16px;
    padding: 1rem 1.2rem;
    margin: 0.3rem 0 1rem;
    font-size: 0.88rem;
    color: #5a7060;
    line-height: 1.7;
    box-shadow: 0 2px 10px rgba(168,213,186,0.2);
    animation: softFadeUp 0.45s ease both;
    display: flex;
    align-items: flex-start;
    gap: 10px;
}
.suggestion-icon {
    font-size: 18px;
    flex-shrink: 0;
    margin-top: 1px;
}

/* ── Breath banner ── */
.breath-banner {
    text-align: center;
    padding: 0.6rem 1rem;
    background: rgba(255,255,255,0.6);
    border-radius: 12px;
    border: 1px solid rgba(180,160,220,0.12);
    margin-bottom: 1.2rem;
    font-size: 0.82rem;
    color: #a898c0;
    font-style: italic;
    letter-spacing: 0.02em;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.7) !important;
    border: 1px solid rgba(180,160,220,0.2) !important;
    border-radius: 16px !important;
    box-shadow: 0 2px 10px rgba(140,120,180,0.06) !important;
}
[data-testid="stExpander"] summary {
    color: #9b8cad !important;
    font-size: 0.82rem !important;
    font-family: 'Nunito', sans-serif !important;
}

/* ── Chat input ── */
[data-testid="stBottom"] {
    background: linear-gradient(to top, #f0ebf8 50%, transparent) !important;
    padding: 1.2rem 0 0 !important;
}
[data-testid="stChatInput"] {
    background: #ffffff !important;
    border: 1.5px solid rgba(180,160,220,0.3) !important;
    border-radius: 24px !important;
    box-shadow: 0 4px 20px rgba(140,120,180,0.1) !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #a898c8 !important;
    box-shadow: 0 4px 24px rgba(140,120,180,0.18), 0 0 0 4px rgba(168,200,220,0.15) !important;
}
[data-testid="stChatInput"] textarea {
    color: #4a4060 !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.93rem !important;
    font-weight: 400 !important;
    background: transparent !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #c0b0d8 !important;
    font-style: italic !important;
}
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #a898c8 0%, #a8d5ba 100%) !important;
    border-radius: 18px !important;
    transition: opacity 0.2s ease, transform 0.15s ease !important;
}
[data-testid="stChatInput"] button:hover {
    opacity: 0.88 !important;
    transform: scale(1.04) !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] p {
    color: #a898c0 !important;
    font-size: 0.83rem !important;
    font-style: italic !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(168,152,200,0.25); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: rgba(168,152,200,0.45); }

/* ── Animations ── */
@keyframes softFadeDown {
    from { opacity: 0; transform: translateY(-14px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes softFadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes bubbleIn {
    from { opacity: 0; transform: scale(0.97) translateY(8px); }
    to   { opacity: 1; transform: scale(1) translateY(0); }
}

/* ── Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stStatusWidget"] { display: none; }
</style>
""", unsafe_allow_html=True)


def render_header():
    st.markdown("""
<div class="emote-header">
  <div class="emote-logo">emote<span> ✦</span></div>
  <div class="emote-subtitle">An AI that listens and understands how you feel</div>
  <div class="emote-tagline">A gentle space, just for you 🌿</div>
</div>
<hr class="calm-divider">
<div class="breath-banner">🕊️ Take a deep breath. You're safe here.</div>
""", unsafe_allow_html=True)


# Softer emotion presentation for light/calm UI
CALM_EMOTION_META = {
    "joy":      {"emoji": "☀️", "label": "Joy",      "ok": "that's wonderful",     "color": "#b07d10", "bg": "#fff8e1", "border": "#f5d06a"},
    "sadness":  {"emoji": "🌧️", "label": "Sadness",  "ok": "it's okay to feel this","color": "#2e6da4", "bg": "#e8f2fc", "border": "#90bce8"},
    "anger":    {"emoji": "🌶️", "label": "Frustrated","ok": "your feelings are valid","color": "#a0522d", "bg": "#fdf0e8", "border": "#f0b08a"},
    "fear":     {"emoji": "🍂", "label": "Anxious",  "ok": "you're not alone",      "color": "#7a5c00", "bg": "#fdf6e3", "border": "#e8cc80"},
    "love":     {"emoji": "🌸", "label": "Love",     "ok": "hold onto that warmth", "color": "#9c3068", "bg": "#fce8f3", "border": "#f0a8cc"},
    "surprise": {"emoji": "🌈", "label": "Surprised","ok": "give yourself a moment", "color": "#5a3a9a", "bg": "#f0ebfc", "border": "#c0a8f0"},
    "neutral":  {"emoji": "🌿", "label": "Calm",     "ok": "steady and present",    "color": "#3a6e52", "bg": "#eef6f1", "border": "#a8d5ba"},
}

CALM_SUGGESTIONS = {
    "sadness": ("🫂", "You don't have to carry this alone. Consider reaching out to someone you trust, or simply be gentle with yourself today."),
    "anger":   ("🍃", "When frustration rises, even one slow breath can help. Step away briefly if you need — it's okay to take space."),
    "fear":    ("🌱", "Ground yourself: name 5 things you can see right now. You're here, you're safe, one moment at a time."),
    "joy":     ("✨", "This is a beautiful feeling — hold onto it. Maybe share it with someone who'd love to hear it too."),
    "love":    ("💛", "That warmth you're feeling matters. Cherish it and let it flow outward."),
    "surprise":("🌬️", "Give yourself permission to sit with the unexpected. There's no rush to figure it all out right now."),
}


def render_emotion_badge(emotion: str):
    m = CALM_EMOTION_META.get(emotion, CALM_EMOTION_META["neutral"])
    st.markdown(f"""
<div class="emotion-section">
  <span class="emotion-label-text">how you're feeling</span>
  <span class="emotion-pill" style="color:{m['color']};background:{m['bg']};border-color:{m['border']}">
    <span style="font-size:16px">{m['emoji']}</span>
    {m['label']}
    <span class="emotion-ok">— {m['ok']}</span>
  </span>
</div>
""", unsafe_allow_html=True)


def render_suggestion(emotion: str):
    if emotion in CALM_SUGGESTIONS:
        icon, text = CALM_SUGGESTIONS[emotion]
        st.markdown(f"""
<div class="suggestion-card">
  <span class="suggestion-icon">{icon}</span>
  <span>{text}</span>
</div>
""", unsafe_allow_html=True)
