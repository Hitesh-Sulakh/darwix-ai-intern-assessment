from __future__ import annotations

import re
from typing import List


def segment_narrative(text: str, min_segments: int = 3) -> List[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        raise ValueError("Input narrative cannot be empty.")

    raw = re.split(r"(?<=[.!?])\s+", cleaned)
    segments = [s.strip() for s in raw if s.strip()]

    if len(segments) >= min_segments:
        return segments

    words = cleaned.split()
    chunk_size = max(1, len(words) // min_segments)
    rebuilt = []
    for i in range(0, len(words), chunk_size):
        rebuilt.append(" ".join(words[i : i + chunk_size]))
    return rebuilt[: max(min_segments, len(rebuilt))]
