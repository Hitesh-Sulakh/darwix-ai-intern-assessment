from __future__ import annotations

from dataclasses import dataclass
import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


@dataclass(frozen=True)
class EmotionResult:
    label: str
    score: float
    intensity: float


_ANALYZER = SentimentIntensityAnalyzer()

_POSITIVE_TERMS = {
    "great",
    "excellent",
    "amazing",
    "awesome",
    "happy",
    "thrilled",
    "love",
    "success",
    "win",
    "fantastic",
    "brilliant",
    "thank",
}

_NEGATIVE_TERMS = {
    "bad",
    "terrible",
    "awful",
    "frustrated",
    "angry",
    "upset",
    "delay",
    "problem",
    "issue",
    "failed",
    "broken",
    "unhappy",
}

_CONCERNED_TERMS = {
    "worried",
    "concerned",
    "uncertain",
    "risk",
    "maybe",
    "perhaps",
    "not sure",
    "difficult",
}


def _keyword_signal(text: str) -> float:
    tokens = re.findall(r"[a-z']+", text.lower())
    if not tokens:
        return 0.0

    positive_hits = sum(1 for token in tokens if token in _POSITIVE_TERMS)
    negative_hits = sum(1 for token in tokens if token in _NEGATIVE_TERMS)

    signal = (positive_hits - negative_hits) / max(4, len(tokens) * 0.35)
    return max(-1.0, min(1.0, signal))


def _intensity_boost(text: str, base_intensity: float) -> float:
    exclamations = text.count("!")
    caps_words = len(re.findall(r"\b[A-Z]{3,}\b", text))
    boost = min(0.24, exclamations * 0.04 + caps_words * 0.03)
    return min(1.0, max(0.05, base_intensity + boost))


def detect_emotion(text: str) -> EmotionResult:
    normalized = text.strip()
    scores = _ANALYZER.polarity_scores(normalized)
    compound = scores["compound"]

    keyword = _keyword_signal(normalized)
    combined = 0.72 * compound + 0.28 * keyword
    combined = max(-1.0, min(1.0, combined))

    lower = normalized.lower()
    has_concern = any(term in lower for term in _CONCERNED_TERMS)
    has_question = "?" in normalized

    if combined >= 0.52:
        label = "excited" if (normalized.count("!") >= 1 or combined > 0.72) else "positive"
    elif combined <= -0.52:
        label = "frustrated"
    elif has_concern and combined < -0.08:
        label = "concerned"
    elif has_question and -0.18 <= combined <= 0.18:
        label = "inquisitive"
    else:
        label = "neutral"

    intensity = _intensity_boost(normalized, abs(combined))
    return EmotionResult(label=label, score=round(combined, 4), intensity=intensity)


def map_voice_parameters(emotion: EmotionResult) -> dict:
    base_rate = 178
    base_volume = 0.93
    base_pitch = 146

    profile_map = {
        "excited": {
            "rate": int(base_rate + 34 + 44 * emotion.intensity),
            "volume": round(min(1.0, base_volume + 0.06 * emotion.intensity), 2),
            "pitch_hz": int(base_pitch + 28 + 35 * emotion.intensity),
            "pause_ms": 90,
            "voice_hint": "Samantha",
        },
        "positive": {
            "rate": int(base_rate + 18 + 30 * emotion.intensity),
            "volume": round(min(1.0, base_volume + 0.03 * emotion.intensity), 2),
            "pitch_hz": int(base_pitch + 14 + 26 * emotion.intensity),
            "pause_ms": 120,
            "voice_hint": "Samantha",
        },
        "frustrated": {
            "rate": int(base_rate - 24 - 28 * emotion.intensity),
            "volume": round(max(0.72, base_volume - 0.04 * emotion.intensity), 2),
            "pitch_hz": int(base_pitch - 20 - 18 * emotion.intensity),
            "pause_ms": 220,
            "voice_hint": "Daniel",
        },
        "concerned": {
            "rate": int(base_rate - 16 - 16 * emotion.intensity),
            "volume": round(max(0.74, base_volume - 0.03 * emotion.intensity), 2),
            "pitch_hz": int(base_pitch - 12 - 12 * emotion.intensity),
            "pause_ms": 240,
            "voice_hint": "Moira",
        },
        "inquisitive": {
            "rate": int(base_rate - 6 + 10 * emotion.intensity),
            "volume": round(base_volume, 2),
            "pitch_hz": int(base_pitch + 6 + 10 * emotion.intensity),
            "pause_ms": 180,
            "voice_hint": "Samantha",
        },
        "neutral": {
            "rate": int(base_rate - 4 + 8 * emotion.intensity),
            "volume": round(base_volume, 2),
            "pitch_hz": int(base_pitch + 2 * emotion.intensity),
            "pause_ms": 160,
            "voice_hint": "Samantha",
        },
    }

    return profile_map.get(emotion.label, profile_map["neutral"])
