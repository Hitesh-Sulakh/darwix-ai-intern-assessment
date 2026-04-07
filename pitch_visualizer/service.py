from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .image_gen import generate_image
from .prompt_engineering import prompts_for_segments
from .segment import segment_narrative


def run_pitch_visualizer(text: str, style: str, output_dir: Path) -> dict:
    segments = segment_narrative(text, min_segments=3)
    prompts = prompts_for_segments(segments, style=style)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir.mkdir(parents=True, exist_ok=True)

    panels = []
    engines = []
    for i, (segment, prompt) in enumerate(zip(segments, prompts), start=1):
        path = output_dir / f"story_{timestamp}_panel_{i}.png"
        image_path, engine = generate_image(prompt, path)
        panels.append(
            {
                "segment": segment,
                "engineered_prompt": prompt,
                "image_file": str(image_path),
                "image_url": f"/{image_path.as_posix()}",
                "style": style,
            }
        )
        engines.append(engine)

    return {
        "input_text": text,
        "style": style,
        "panel_count": len(panels),
        "generation_engines": engines,
        "panels": panels,
    }
