from __future__ import annotations

from typing import List


def style_library() -> dict:
    return {
        "cinematic": "cinematic lighting, shallow depth of field, high detail, expressive composition",
        "digital-art": "vibrant digital illustration, textured brushwork, dramatic perspective",
        "photoreal": "photorealistic scene, natural light, realistic materials, documentary framing",
        "sketch": "storyboard sketch style, pencil strokes, tonal shading, concept art look",
    }


def engineer_prompt(segment: str, style: str = "cinematic") -> str:
    styles = style_library()
    style_desc = styles.get(style, styles["cinematic"])

    return (
        "Create a compelling visual frame for a business story. "
        f"Scene focus: {segment}. "
        "Show clear subject, setting, and emotional tone; avoid text overlays. "
        f"Art direction: {style_desc}."
    )


def prompts_for_segments(segments: List[str], style: str = "cinematic") -> List[str]:
    return [engineer_prompt(segment=s, style=style) for s in segments]
