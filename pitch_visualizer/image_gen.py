from __future__ import annotations

import os
import textwrap
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont
from dotenv import load_dotenv

load_dotenv()


def _placeholder_image(prompt: str, output_path: Path) -> Path:
    img = Image.new("RGB", (1024, 1024), color=(245, 241, 232))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()

    draw.rectangle([(40, 40), (984, 984)], outline=(22, 44, 67), width=5)
    draw.text((64, 72), "Storyboard Placeholder", fill=(22, 44, 67), font=font)

    wrapped = textwrap.fill(prompt, width=55)
    draw.text((64, 140), wrapped, fill=(44, 58, 76), font=font)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path, format="PNG")
    return output_path


def _hf_generate(prompt: str, output_path: Path, model: str, api_key: str) -> Path:
    url = f"https://api-inference.huggingface.co/models/{model}"
    headers = {"Authorization": f"Bearer {api_key}"}
    response = requests.post(url, headers=headers, json={"inputs": prompt}, timeout=120)
    response.raise_for_status()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image = Image.open(BytesIO(response.content))
    image.save(output_path, format="PNG")
    return output_path


def generate_image(prompt: str, output_path: Path) -> tuple[Path, str]:
    api_key = os.getenv("HUGGINGFACE_API_KEY", "").strip()
    model = os.getenv("HF_IMAGE_MODEL", "stabilityai/stable-diffusion-2-1").strip()

    if api_key:
        try:
            return _hf_generate(prompt, output_path, model, api_key), "huggingface"
        except Exception:
            pass

    return _placeholder_image(prompt, output_path), "placeholder"
