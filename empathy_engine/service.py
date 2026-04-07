from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .emotion import detect_emotion, map_voice_parameters
from .tts import synthesize_to_file


def run_empathy_engine(text: str, output_dir: Path) -> dict:
    if not text or not text.strip():
        raise ValueError("Input text cannot be empty.")

    emotion = detect_emotion(text)
    params = map_voice_parameters(emotion)

    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    audio_path = output_dir / f"empathy_{emotion.label}_{timestamp}.wav"
    synthesize_to_file(text=text.strip(), params=params, output_path=audio_path)

    return {
        "input_text": text,
        "emotion": emotion.label,
        "emotion_score": emotion.score,
        "intensity": emotion.intensity,
        "voice_parameters": params,
        "audio_file": str(audio_path),
    }
