from __future__ import annotations

import argparse
import json
from pathlib import Path

from .service import run_pitch_visualizer


def main() -> None:
    parser = argparse.ArgumentParser(description="The Pitch Visualizer CLI")
    parser.add_argument("--text", required=True, help="Narrative text (3-5 sentences recommended)")
    parser.add_argument(
        "--style",
        default="cinematic",
        choices=["cinematic", "digital-art", "photoreal", "sketch"],
        help="Visual style",
    )
    parser.add_argument("--out-dir", default="outputs/pitch", help="Output directory for images")
    args = parser.parse_args()

    result = run_pitch_visualizer(text=args.text, style=args.style, output_dir=Path(args.out_dir))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
