<div align="center">

<br/>

```
  ███████╗███╗   ███╗ ██████╗ ████████╗███████╗
  ██╔════╝████╗ ████║██╔═══██╗╚══██╔══╝██╔════╝
  █████╗  ██╔████╔██║██║   ██║   ██║   █████╗  
  ██╔══╝  ██║╚██╔╝██║██║   ██║   ██║   ██╔══╝  
  ███████╗██║ ╚═╝ ██║╚██████╔╝   ██║   ███████╗
  ╚══════╝╚═╝     ╚═╝ ╚═════╝    ╚═╝   ╚══════╝
```

**✦ An AI that listens and understands how you feel ✦**

*A gentle space, just for you 🌿*

<br/>

![Python](https://img.shields.io/badge/Python-3.9+-a8d5ba?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-c5b8e8?style=flat-square&logo=streamlit&logoColor=white)
![OpenRouter](https://img.shields.io/badge/OpenRouter-API-f0a8cc?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-b8dfc9?style=flat-square)

</div>

---

## 🌿 What is Emote?

**Emote** is a calming, emotion-aware chatbot built with Streamlit and powered by Claude via OpenRouter. It doesn't just respond to what you say — it picks up on *how* you're feeling and reflects that back gently with an emotion label, a supportive suggestion, and a visual emotional journey over time.

Think of it as a safe space to express yourself, not a clinical tool.

---

## ✨ Features

- 🧠 **Emotion detection** — identifies joy, sadness, anger, fear, love, surprise, or neutral from your messages
- 🏷️ **Emotion badge** — softly surfaces how you're feeling after each reply
- 💛 **Gentle suggestions** — grounding tips and affirmations tailored to your emotional state
- 📊 **Emotional journey tracker** — a quiet chart of your emotional arc through the conversation
- 🎨 **Calm, beautiful UI** — soft purples, sage greens, smooth animations — nothing harsh

---

## 🖼️ Preview

> *A calm chat interface with soft gradients, emotion-aware badges, and supportive messages.*

```
┌─────────────────────────────────────────────┐
│           emote ✦                           │
│   An AI that listens and understands        │
│         how you feel 🌿                     │
├─────────────────────────────────────────────┤
│  👤  I've been feeling really overwhelmed   │
│      lately with everything going on...     │
│                                             │
│  🤖  That sounds really heavy to carry.    │
│      It makes sense to feel that way        │
│      when so much is happening at once...  │
│                                             │
│  🌧️ Sadness — it's okay to feel this       │
│  🫂 You don't have to carry this alone...  │
└─────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- An [OpenRouter](https://openrouter.ai) account and API key (free tier available)

---

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/emote.git
cd emote
```

### 2. Create a virtual environment

```bash
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Create the secrets file Streamlit expects:

```bash
mkdir -p .streamlit
cp .streamlit/secrets.example.toml .streamlit/secrets.toml
```

Then open `.streamlit/secrets.toml` and replace the placeholder:

```toml
OPENROUTER_API_KEY = "your-actual-key-here"
```

> 🔒 `secrets.toml` is already in `.gitignore` — it will never be committed.

### 5. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` 🎉

---

## ☁️ Deploy on Streamlit Cloud (free)

1. Push your repo to GitHub (without `secrets.toml`)
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo
3. In **Advanced settings → Secrets**, paste:
   ```toml
   OPENROUTER_API_KEY = "your-actual-key-here"
   ```
4. Hit **Deploy** — your app will be live at a public URL in minutes

---

## 📁 Project Structure

```
emote/
├── app.py              # Main entry point — Streamlit app logic
├── api.py              # OpenRouter API call + emotion parsing
├── config.py           # Model config, emotion styles, suggestions, system prompt
├── ui.py               # All styling and UI components
├── requirements.txt    # Python dependencies
├── .gitignore          # Keeps secrets and clutter out of git
└── .streamlit/
    ├── secrets.toml         # 🔒 YOUR KEY GOES HERE (not committed)
    └── secrets.example.toml # Safe template to share
```

---

## 🎭 Supported Emotions

| Emotion | Icon | Colour |
|---------|------|--------|
| Joy | ☀️ | Warm yellow |
| Sadness | 🌧️ | Soft blue |
| Anger | 🌶️ | Muted terracotta |
| Fear | 🍂 | Amber |
| Love | 🌸 | Rose pink |
| Surprise | 🌈 | Soft violet |
| Neutral | 🌿 | Sage green |

---

## ⚙️ Configuration

All core settings live in `config.py`:

| Variable | What it controls |
|----------|-----------------|
| `MODEL` | The OpenRouter model used (`anthropic/claude-3-haiku` by default) |
| `SYSTEM_PROMPT` | How the AI is instructed to behave |
| `EMOTION_STYLE` | Colors/icons for each emotion |
| `SUGGESTIONS` | The supportive tip shown per emotion |

To swap the model, just update `MODEL` in `config.py` — any model on OpenRouter works.

---

## 🛡️ A Note on Privacy

Emote does not store, log, or send your conversations anywhere beyond the OpenRouter API call needed to generate a response. Conversation history lives only in your browser session and disappears when you close the tab.

---

## 🤝 Contributing

Contributions are warmly welcome. Open an issue to discuss ideas, or submit a pull request.

1. Fork the repo
2. Create a branch: `git checkout -b feature/your-idea`
3. Commit your changes: `git commit -m "Add: your idea"`
4. Push: `git push origin feature/your-idea`
5. Open a Pull Request

---

## 📄 License

MIT — use it, remix it, make it yours.

---

<div align="center">

*Made with 🌿 and a lot of empathy*

**Take a deep breath. You're safe here.**

</div>
