"""
YouTube Video & Transcript Extractor using yt-dlp and YouTube Transcript API
"""

import os
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

class YouTubeExtractor:
    def __init__(self, cookies_path: str = None):
        self.cookies_path = cookies_path

    def get_transcript(self, video_url: str) -> str:
        """Extract transcript from YouTube video URL"""
        video_id = self._extract_video_id(video_url)
        try:
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
            full_text = " ".join([item['text'] for item in transcript_list])
            return full_text
        except Exception as e:
            raise RuntimeError(f"Failed to fetch transcript: {e}")

    def download_video(self, video_url: str, output_path: str = "downloads") -> str:
        """Download YouTube video in high quality"""
        os.makedirs(output_path, exist_ok=True)
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': os.path.join(output_path, '%(id)s.%(ext)s'),
        }
        if self.cookies_path and os.path.exists(self.cookies_path):
            ydl_opts['cookiefile'] = self.cookies_path

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            filename = ydl.prepare_filename(info)
            return filename

    def _extract_video_id(self, url: str) -> str:
        if "youtu.be/" in url:
            return url.split("youtu.be/")[1].split("?")[0]
        elif "watch?v=" in url:
            return url.split("watch?v=")[1].split("&")[0]
        return url