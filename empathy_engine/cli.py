from __future__ import annotations

import argparse
import json
from pathlib import Path

from .service import run_empathy_engine


def main() -> None:
    parser = argparse.ArgumentParser(description="The Empathy Engine CLI")
    parser.add_argument("--text", required=True, help="Input text to synthesize")
    parser.add_argument(
        "--out-dir",
        default="outputs/empathy",
        help="Directory where audio files should be written",
    )
    args = parser.parse_args()

    result = run_empathy_engine(args.text, Path(args.out_dir))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
