# YouTube Shorts Automator 🎬⚡

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32.0-FF4B4B.svg?logo=streamlit)](https://streamlit.io/)
[![Gemini AI](https://img.shields.io/badge/Google-Gemini-4285F4.svg?logo=google)](https://ai.google.dev/)

**YouTube Shorts Automator** is a full-stack web application that takes any long YouTube video URL, extracts transcripts, leverages **Google Gemini AI** to detect viral hook segments, and generates vertical short-form videos with subtitles ready for YouTube Shorts, TikTok, and Instagram Reels.

---

## 🏗️ Core Architecture & Features

```
+-------------------------------------------------------------+
|                     Streamlit Web UI                        |
|   - YouTube URL Input   - Gemini API Key   - Cookie Upload  |
+------------------------------+------------------------------+
                               |
                               v
+-------------------------------------------------------------+
|                   Core Processing Engine                    |
|  1. yt-dlp (Video Download)                                 |
|  2. youtube-transcript-api (Transcript Extraction)          |
|  3. Google Gemini API (Viral Highlight & Hook Detection)    |
|  4. FFmpeg / MoviePy (Vertical Slicing & Subtitles)         |
+-------------------------------------------------------------+
```

### Key Capabilities
- **Automated Transcript Extraction**: Fast retrieval of timestamps and text.
- **Gemini AI Highlight Detection**: Uses Google Gemini to find top viral moments and high-retention hooks.
- **YouTube Cookies Support**: Upload a `cookies.txt` file to bypass bot restrictions or handle restricted/private videos.
- **Interactive Web Dashboard**: Beautiful Streamlit UI for monitoring and previewing.

---

## 📂 Project Structure

```
yt-shorts-automator/
├── core/
│   ├── extractor.py       # yt-dlp & transcript downloader
│   └── ai_processor.py    # Google Gemini highlight analyzer
├── templates/             # HTML / UI assets
├── app.py                 # Streamlit web application entrypoint
├── Dockerfile             # Production container setup
├── requirements.txt       # Python dependencies
└── README.md              # Documentation
```

---

## ⚡ Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/sumaldevservices-alt/yt-shorts-automator.git
cd yt-shorts-automator
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run the Streamlit Web UI
```bash
streamlit run app.py
```

---

## 🐳 Docker Deployment

```bash
docker build -t yt-shorts-automator .
docker run -p 8501:8501 yt-shorts-automator
```

---

## 📄 License

MIT License - Free for personal and commercial use.