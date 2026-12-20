<div align="center">

# 🎬 AI Video Assistant

### Turn long videos into transcripts, summaries and grounded Q&A

![Python 3](https://img.shields.io/badge/Python%203-informational?style=flat-square)
![NLP](https://img.shields.io/badge/NLP-informational?style=flat-square)
![LLMs-ready](https://img.shields.io/badge/LLMs-ready-informational?style=flat-square)
![Speech Processing-ready](https://img.shields.io/badge/Speech%20Processing-ready-informational?style=flat-square)
![No Dependencies](https://img.shields.io/badge/No%20Dependencies-informational?style=flat-square)

**Built by S Thomas · Final-year B.Tech CSE '27 · AI/ML Engineer**

</div>

---

## 📖 Overview

Long videos hide the 5 minutes you actually need. Paste a transcript (`.srt`, `.vtt` or plain text) and this assistant produces an **extractive summary**, **key points**, and **timestamped Q&A** — answers are retrieved from the transcript itself, so every answer points back to the exact moment in the video instead of being invented.

## ✨ Features

- **Transcript parsing** — SRT, VTT and plain text with timestamps
- **Extractive summary** — TF-scored key sentences, in original order
- **Key points** — most important terms at a glance
- **Grounded Q&A** — answers retrieved from transcript chunks with timestamps
- **Reading stats** — word count and estimated reading time
- **Animated dashboard** — paste, summarise, ask
- **Zero dependencies** — pure Python standard library

## 🏗️ Architecture

```text
Video ──► Speech-to-text (Whisper, production) ──► Transcript (SRT/VTT/text)
                                                          │
                              Parser ──► Timestamped chunks
                                                          │
                    ┌─────────────┼─────────────────┐
                Summary       Key points        Q&A retrieval
             (TF-scored)    (term frequency)  (chunk + timestamp)
```

## 🖼️ Dashboard / Screenshots

Run the project locally (steps below) and open the animated dark-glass dashboard at
**http://localhost:8000** — or simply open `dashboard.html` directly in your browser
for demo mode. To add screenshots to this README on GitHub, save images under
`docs/` and reference them like `![Dashboard](docs/dashboard.png)`.

## 🚀 Installation

> **Good news:** no external dependencies. Python 3.10+ standard library only.

```bash
# 1. Clone the repository
git clone https://github.com/Thomas0891/ai-video-assistant.git

# 2. Enter the project folder
cd ai-video-assistant

# 3. (Optional) verify Python
python3 --version
```

## ▶️ Run

```bash
# Start the dashboard + API server
python3 server.py
```

Then open **http://localhost:8000** in your browser.

```bash
# Or run the core engine demo in the terminal
python3 core.py
```

## 🧭 Usage — Step by Step

1. Start the server: `python3 server.py` and open http://localhost:8000
2. Paste a transcript (SRT/VTT/plain text) or load the built-in sample
3. Read the summary and key points
4. Ask a question about the video — get the answer with its timestamp
5. Jump to that timestamp in the original video to verify
6. Run `python3 core.py` for a terminal demo on the sample transcript

## 🧪 Testing

```bash
python3 -m unittest discover -s tests -v
```

All unit tests should pass before you change any code — run them again after edits.

## 📁 Project Structure

```text
ai-video-assistant/
├── core.py          # Tested core engine (pure Python)
├── server.py        # Local API + dashboard server (stdlib only)
├── dashboard.html   # Animated dashboard UI
├── static/          # Dashboard assets served by server.py
├── tests/           # Unit tests (unittest)
├── requirements.txt # No external dependencies
└── README.md        # You are here
```

## 🛠️ Tech Stack

`Python` · `NLP` · `LLMs-ready design` · `Speech Processing-ready` · `TF Scoring`

## 🔮 Future Improvements

- Whisper speech-to-text so raw video/audio files work directly
- LLM abstractive summaries and chapter generation
- YouTube URL input with automatic caption fetching
- Multi-language transcripts and translation
- Export notes to PDF / Notion with timestamp links

## ⚠️ Honest Limitations

This demo starts from transcript text; production adds Whisper speech-to-text for raw video/audio. Summaries are extractive (real sentences from the transcript) — accurate and grounded, but less fluent than LLM-written summaries.

---

## 👨‍💻 Author

**S Thomas** — Final-year B.Tech CSE '27 · AI/ML Engineer  
Machine Learning · Computer Vision · Generative AI

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-0ea5e9?style=for-the-badge)](https://portfolio-gamma-sable-67.vercel.app)
[![GitHub](https://img.shields.io/badge/GitHub-Thomas0891-181717?style=for-the-badge&logo=github)](https://github.com/Thomas0891)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0a66c2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/thomas-joseph28)

> Open to full-time AI/ML Engineer, Data Scientist and Data Analyst roles across India and remote from **Q2 2027**.

