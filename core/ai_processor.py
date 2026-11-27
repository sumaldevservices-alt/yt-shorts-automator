"""
Google Gemini API Integration for Viral Highlight Detection & Hook Generation
"""

import os
import httpx
from typing import List, Dict, Any

class GeminiHighlightAnalyzer:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"

    async def analyze_transcript(self, transcript: str) -> List[Dict[str, Any]]:
        """Analyze transcript using Gemini to find top viral 60-second clips"""
        headers = {"Content-Type": "application/json"}
        prompt = f"""
You are an expert viral YouTube Shorts and TikTok content creator.
Analyze the following video transcript and identify the top 3 most engaging, high-retention 30-60 second segments suitable for vertical short-form videos.
Return a valid JSON list with objects containing:
- title: catchy hook title
- start_keyword: keyword or phrase marking the start
- end_keyword: keyword marking the end
- reason: why this will go viral

Transcript:
{transcript[:15000]}
"""
        payload = {
            "contents": [{"parts": [{"text": prompt}]}]
        }
        
        async with httpx.AsyncClient(timeout=45.0) as client:
            resp = await client.post(f"{self.endpoint}?key={self.api_key}", json=payload, headers=headers)
            if resp.status_code == 200:
                data = resp.json()
                # Parse response from Gemini
                return data
            else:
                raise RuntimeError(f"Gemini API error: {resp.text}")