# config.py — Emotion definitions, styles, suggestions, and system prompt

MODEL = "anthropic/claude-3-haiku"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

SYSTEM_PROMPT = """You are a warm, empathetic conversational AI that responds to how the user is feeling.
After every reply, on a new line, output exactly: EMOTION: <one of: joy, sadness, anger, fear, love, surprise, neutral>
Choose the emotion that best describes what the user expressed. Your reply should be natural, supportive,
and conversational — never robotic. Keep responses concise (2-4 sentences).
Do not repeat the emotion word in your reply text."""

EMOTION_STYLE = {
    "joy":      {"icon": "✦", "color": "#f5c542", "bg": "rgba(245,197,66,0.12)",  "border": "rgba(245,197,66,0.35)"},
    "sadness":  {"icon": "◈", "color": "#60a5fa", "bg": "rgba(96,165,250,0.10)",  "border": "rgba(96,165,250,0.30)"},
    "anger":    {"icon": "◉", "color": "#f87171", "bg": "rgba(248,113,113,0.10)", "border": "rgba(248,113,113,0.30)"},
    "fear":     {"icon": "◌", "color": "#fb923c", "bg": "rgba(251,146,60,0.10)",  "border": "rgba(251,146,60,0.30)"},
    "love":     {"icon": "♡", "color": "#f472b6", "bg": "rgba(244,114,182,0.10)", "border": "rgba(244,114,182,0.30)"},
    "surprise": {"icon": "◎", "color": "#a78bfa", "bg": "rgba(167,139,250,0.10)", "border": "rgba(167,139,250,0.30)"},
    "neutral":  {"icon": "○", "color": "#6b7280", "bg": "rgba(107,114,128,0.10)", "border": "rgba(107,114,128,0.25)"},
}

SUGGESTIONS = {
    "sadness": "Take a short break or reach out to someone you trust — you don't have to carry this alone.",
    "anger":   "Slow, deep breaths can help. Stepping away briefly often brings clarity.",
    "fear":    "Try grounding yourself: name 5 things you can see around you right now.",
    "joy":     "Hold onto this energy — maybe channel it into something creative today.",
    "love":    "That warmth matters. Cherish it.",
    "surprise":"Give yourself a moment. It's okay to sit with the unexpected.",
}
