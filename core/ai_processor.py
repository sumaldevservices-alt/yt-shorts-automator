"""
Google Gemini API integration for viral highlight detection & hook generation.
"""

import json
import os
import re
from typing import Any, Dict, List

import httpx

DEFAULT_MODEL = "gemini-1.5-flash"


class GeminiHighlightAnalyzer:
    def __init__(self, api_key: str = None, model: str = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.model = model or os.getenv("GEMINI_MODEL", DEFAULT_MODEL)
        self.endpoint = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent"
        )

    async def analyze_transcript(self, transcript: str) -> List[Dict[str, Any]]:
        """Ask Gemini for the top viral 30-60 second segments in a transcript."""
        if not self.api_key:
            raise ValueError("Gemini API key is missing")

        prompt = f"""
You are an expert viral YouTube Shorts and TikTok content creator.
Analyze the following video transcript and identify the top 3 most engaging,
high-retention 30-60 second segments suitable for vertical short-form videos.
Return ONLY a valid JSON list with objects containing:
- title: catchy hook title
- start_keyword: keyword or phrase marking the start
- end_keyword: keyword marking the end
- reason: why this will go viral

Transcript:
{transcript[:15000]}
"""
        payload = {"contents": [{"parts": [{"text": prompt}]}]}

        async with httpx.AsyncClient(timeout=45.0) as client:
            resp = await client.post(
                self.endpoint,
                params={"key": self.api_key},
                json=payload,
            )
        if resp.status_code != 200:
            raise RuntimeError(f"Gemini API error ({resp.status_code}): {resp.text}")
        text = self._extract_text(resp.json())
        return self._parse_segments(text)

    @staticmethod
    def _extract_text(data: Dict[str, Any]) -> str:
        try:
            parts = data["candidates"][0]["content"]["parts"]
        except (KeyError, IndexError, TypeError):
            raise RuntimeError("Unexpected Gemini response shape")
        return "".join(str(part.get("text", "")) for part in parts)

    @staticmethod
    def _parse_segments(text: str) -> List[Dict[str, Any]]:
        cleaned = text.strip()
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
        try:
            parsed = json.loads(cleaned)
        except json.JSONDecodeError:
            start, end = cleaned.find("["), cleaned.rfind("]")
            if start == -1 or end <= start:
                raise RuntimeError("Gemini did not return valid JSON")
            parsed = json.loads(cleaned[start : end + 1])
        if isinstance(parsed, dict):
            parsed = parsed.get("segments") or parsed.get("clips") or []
        if not isinstance(parsed, list):
            raise RuntimeError("Gemini returned an unexpected JSON shape")
        return [item for item in parsed if isinstance(item, dict)]
