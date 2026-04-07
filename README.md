# Darwix AI Internship Assignment - Completed

This repository contains both required challenge projects:

1. **The Empathy Engine**: Detects text emotion and generates modulated speech audio.
2. **The Pitch Visualizer**: Splits narrative text into scenes, engineers visual prompts, and generates storyboard panels.

## Tech Stack

- Python 3.10+
- FastAPI + Uvicorn
- Hybrid sentiment analysis (VADER + lexical signal)
- macOS `say` expressive speech synthesis (with pyttsx3 fallback)
- PIL for image handling
- Optional Hugging Face text-to-image API

## Project Structure

- `empathy_engine/` - Challenge 1 implementation
- `pitch_visualizer/` - Challenge 2 implementation
- `outputs/` - generated audio and image assets
- `main.py` - combined API server

## Setup

```bash
cd /Users/hiteshsulakh/Desktop/Darwix
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

If you want real AI-generated images, set `HUGGINGFACE_API_KEY` in `.env`.
Without a key, the project still runs using generated placeholder images.

## Run - Combined API

```bash
uvicorn main:app --reload
```

Services:
- `GET /empathy/`
- `POST /empathy/synthesize` with `text` form field
- `GET /pitch/`
- `POST /pitch/generate` with `text` and optional `style`
- `POST /pitch/generate/storyboard` with `text` and optional `style` (returns HTML storyboard)

## Challenge 1 - Empathy Engine

### CLI Usage

```bash
python -m empathy_engine.cli --text "Great work team, we closed the deal!" --out-dir outputs/empathy
```

### How it works

1. Input text is analyzed using hybrid scoring (VADER + domain lexical cues + punctuation intensity).
2. Text is classified into richer emotions: `excited`, `positive`, `frustrated`, `concerned`, `inquisitive`, `neutral`.
3. Voice parameters are mapped by emotion:
   - `rate`
   - `volume`
  - computed `pitch_hz`
  - pause cadence (`pause_ms`)
  - voice hint (`voice_hint`)
4. Audio is synthesized to `.wav` in `outputs/empathy/`.

### Design choices

- Hybrid scoring reduces false-neutral classifications on short business sentences.
- Intensity scaling uses sentiment strength plus punctuation/caps cues.
- Voice output uses platform prosody controls (rate, pitch, pause, voice hints) for more natural expression.

## Challenge 2 - Pitch Visualizer

### CLI Usage

```bash
python -m pitch_visualizer.cli \
  --text "Our support team was overloaded. We introduced automation for ticket triage. Response time dropped by 40%. Customer satisfaction climbed quickly." \
  --style cinematic \
  --out-dir outputs/pitch
```

### How it works

1. Narrative is segmented into at least 3 scenes.
2. Each segment is transformed into an engineered visual prompt.
3. Image generation is attempted via Hugging Face API when key is available.
4. If no key or API error, it creates a fallback storyboard image locally.
5. Results are returned as JSON and can be rendered as an HTML storyboard.

### Prompt engineering methodology

For each segment, the system adds:
- scene focus and subject clarity
- explicit visual framing instructions
- style consistency keywords (cinematic, digital-art, photoreal, sketch)
- anti-pattern guidance (avoid text overlays)

## Notes for Evaluators

- Both projects are fully runnable from this single repository.
- All must-have requirements are implemented.
- Bonus features included:
  - intensity-aware voice mapping
  - web endpoints for both projects
  - style-selectable storyboard generation

## Quick Test with curl

```bash
# Empathy Engine
curl -X POST http://127.0.0.1:8000/empathy/synthesize \
  -F "text=I am happy to help you today!"

# Pitch Visualizer JSON
curl -X POST http://127.0.0.1:8000/pitch/generate \
  -F "text=We had long queues. We adopted AI scheduling. Teams delivered faster. Clients noticed the difference." \
  -F "style=digital-art"
```
