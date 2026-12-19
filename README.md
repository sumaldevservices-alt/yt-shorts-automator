<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=10,15,20,25,30&height=210&section=header&text=YT%20Shorts%20Automator&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=turn%20long%20videos%20into%20viral%20short%20hooks&descAlignY=60&descAlign=50&animation=twinkling" width="100%" alt="YouTube Shorts Automator banner" />

<a href="https://github.com/sumaldevservices-alt/yt-shorts-automator">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=21&duration=2800&pause=1000&color=FF4B4B&center=true&vCenter=true&width=700&lines=Paste+a+YouTube+URL+%E2%86%92+get+transcript;Gemini+AI+finds+the+top+30-60s+hooks;Cookies.txt+support+for+restricted+videos;Streamlit+UI+%C2%B7+zero+config" alt="Typing SVG" />
</a>

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Gemini](https://img.shields.io/badge/Google-Gemini%20AI-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-video%20download-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://github.com/yt-dlp/yt-dlp)
[![License](https://img.shields.io/badge/License-MIT-F5A623?style=for-the-badge&logo=open-source-initiative&logoColor=white)](LICENSE)

<p><b>A Streamlit web app that takes a YouTube URL, pulls the transcript, and asks Google Gemini for the strongest 30–60 second viral hooks in the video.</b></p>

</div>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%" height="2" alt="Divider" />

## ⚠️ Current status

This project is in **early development**. The Streamlit UI currently:

- ✅ extracts the video transcript (`youtube-transcript-api`)
- ✅ supports an optional `cookies.txt` upload for restricted videos (`yt-dlp`)
- ✅ asks Gemini (`gemini-1.5-flash` by default) for the top 3 viral segments
- ✅ shows the segments as a table with title, start / end keywords and "why it works"
- 🚧 **not yet implemented:** cutting the clips and burning subtitles into vertical videos (MoviePy / FFmpeg blueprint lives in `requirements.txt`)

## 💻 What the app shows

```
+-------------------------------------------------------------+
|                     Streamlit Web UI                        |
|   - YouTube URL Input   - Gemini API Key   - Cookie Upload  |
+------------------------------+------------------------------+
                               |
                               v
+-------------------------------------------------------------+
|                     Core Flow                               |
|  1. youtube-transcript-api  -> transcript text              |
|  2. Google Gemini API       -> JSON list of viral segments   |
|  3. Streamlit               -> table of hooks + raw JSON    |
+-------------------------------------------------------------+
```

Ask Gemini for the transcript of a long video and you get back something like:

| Title | Start | End | Why it works |
| :--- | :--- | :--- | :--- |
| The one trick nobody talks about | "at 02:15" | "at 03:10" | Opens with a curiosity gap in the first 5 seconds |
| Why most developers fail | "at 08:40" | "at 09:35" | Confession-style hook with high comment bait |

---

## ⚡ Quick Start

### 1. Clone & install

```bash
git clone https://github.com/sumaldevservices-alt/yt-shorts-automator.git
cd yt-shorts-automator
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run the Streamlit UI

```bash
streamlit run app.py
```

Open http://localhost:8501, paste your **Gemini API key** (or export `GEMINI_API_KEY`) and a YouTube URL, then press **🚀 Generate Viral Shorts**.

### 3. Optional settings

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | — | Prefilled in the sidebar |
| `GEMINI_MODEL` | `gemini-1.5-flash` | Any Gemini model that supports `generateContent` |

---

## 🐳 Docker

```bash
docker build -t yt-shorts-automator .
docker run -p 8501:8501 yt-shorts-automator
```

---

## 📂 Project Structure

```text
yt-shorts-automator/
├── core/
│   ├── extractor.py       # yt-dlp & transcript downloader
│   └── ai_processor.py    # Gemini highlight analyzer (JSON parsing + fallbacks)
├── app.py                 # Streamlit web application entrypoint
├── Dockerfile             # Production container setup
├── requirements.txt       # Python dependencies
└── README.md              # You are here
```

---

## 🗺️ Roadmap

- [ ] Cut vertical clips from the top segments with MoviePy / FFmpeg
- [ ] Burn in captions automatically
- [ ] Download the source video with `YouTubeExtractor.download_video`
- [ ] Export a `clips/` folder ready to upload

---

## 📄 License

MIT License — free for personal and commercial use. See [LICENSE](LICENSE).

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=10,15,20,25,30&height=110&section=footer&animation=fadeIn" width="100%" alt="Footer" />

<sub>Built for creators who ship more than one video a week ✦</sub>

</div>
