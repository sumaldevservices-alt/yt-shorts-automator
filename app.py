"""
YouTube Shorts Automator - Streamlit Web UI
"""

import asyncio
import os

import streamlit as st

from core.extractor import YouTubeExtractor
from core.ai_processor import GeminiHighlightAnalyzer

st.set_page_config(page_title="YT Shorts Automator", page_icon="🎬", layout="wide")

st.title("🎬 AI YouTube Shorts & Reels Automator")
st.markdown(
    "Transform long YouTube videos into viral vertical shorts metrics using "
    "**Google Gemini AI** and **yt-dlp**."
)

# Sidebar configuration
st.sidebar.header("🔑 API & Credentials")
gemini_key = st.sidebar.text_input(
    "Gemini API Key", type="password", value=os.getenv("GEMINI_API_KEY", "")
)
gemini_model = st.sidebar.text_input(
    "Gemini Model", value=os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
)

st.sidebar.header("🍪 YouTube Cookies (Optional)")
uploaded_cookies = st.sidebar.file_uploader(
    "Upload cookies.txt (for private/restricted videos)", type=["txt"]
)

cookies_file_path = None
if uploaded_cookies:
    cookies_file_path = "cookies.txt"
    with open(cookies_file_path, "wb") as f:
        f.write(uploaded_cookies.getbuffer())
    st.sidebar.success("Cookies loaded successfully!")

# Main form
video_url = st.text_input(
    "🔗 Enter YouTube Video URL:", placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("🚀 Generate Viral Shorts", type="primary"):
    if not video_url:
        st.error("Please provide a valid YouTube video URL.")
    elif not gemini_key:
        st.error("Please enter your Gemini API Key in the sidebar.")
    else:
        with st.spinner("Extracting transcript and analyzing video with Gemini AI..."):
            try:
                extractor = YouTubeExtractor(cookies_path=cookies_file_path)
                transcript = extractor.get_transcript(video_url)

                st.info(
                    f"Transcript extracted successfully! "
                    f"Length: {len(transcript):,} characters."
                )

                analyzer = GeminiHighlightAnalyzer(api_key=gemini_key, model=gemini_model)
                segments = asyncio.run(analyzer.analyze_transcript(transcript))

                st.success(
                    f"Analysis complete! Top {len(segments)} viral segment"
                    f"{'s' if len(segments) != 1 else ''} identified."
                )

                st.subheader("🎯 Identified Viral Highlights")
                rows = [
                    {
                        "Title": s.get("title", ""),
                        "Start": s.get("start_keyword", ""),
                        "End": s.get("end_keyword", ""),
                        "Why it works": s.get("reason", ""),
                    }
                    for s in segments
                ]
                if rows:
                    st.table(rows)
                else:
                    st.info("Gemini returned no segments for this transcript.")

                with st.expander("Raw JSON"):
                    st.json(segments)

                st.balloons()
            except Exception as e:
                st.error(f"Error processing video: {e}")
