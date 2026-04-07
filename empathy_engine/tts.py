from __future__ import annotations

import platform
import subprocess
import tempfile
from pathlib import Path
from typing import Dict

import pyttsx3


def _with_sentence_pauses(text: str, pause_ms: int) -> str:
    normalized = " ".join(text.split())
    if not normalized:
        return normalized

    pause_tag = f"[[slnc {pause_ms}]]"
    normalized = normalized.replace(". ", f". {pause_tag} ")
    normalized = normalized.replace("! ", f"! {pause_tag} ")
    normalized = normalized.replace("? ", f"? {pause_tag} ")
    return normalized


def _synthesize_with_macos_say(text: str, params: Dict, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    rate = int(params["rate"])
    pitch = int(params["pitch_hz"])
    volume_percent = int(max(0, min(100, float(params["volume"]) * 100)))
    pause_ms = int(params.get("pause_ms", 160))
    voice_hint = str(params.get("voice_hint", "Samantha"))

    # Apple Speech Synthesis inline commands for expressive modulation.
    prosody_text = _with_sentence_pauses(text, pause_ms)
    tagged_text = f"[[rate {rate}]] [[pbas {pitch}]] [[volm {volume_percent}]] {prosody_text}"

    with tempfile.TemporaryDirectory() as tmpdir:
        aiff_path = Path(tmpdir) / "tmp_output.aiff"

        try:
            subprocess.run(["say", "-v", voice_hint, "-o", str(aiff_path), tagged_text], check=True)
        except Exception:
            subprocess.run(["say", "-o", str(aiff_path), tagged_text], check=True)

        subprocess.run(
            ["afconvert", "-f", "WAVE", "-d", "LEI16@22050", str(aiff_path), str(output_path)],
            check=True,
        )

    return output_path


def synthesize_to_file(text: str, params: Dict, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if platform.system() == "Darwin":
        try:
            return _synthesize_with_macos_say(text, params, output_path)
        except Exception:
            pass

    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", int(params["rate"]))
        engine.setProperty("volume", float(params["volume"]))
        engine.save_to_file(text, str(output_path))
        engine.runAndWait()
        return output_path
    except Exception:
        return _synthesize_with_macos_say(text, params, output_path)
