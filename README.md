# JP Transcription Tool

A desktop app for transcribing and translating Japanese audio — built to support active listening practice. Load an audio file, loop any section with a configurable pause, type your transcription, and export when done.

---

## Features

### v1 — Looping Player (current)
- Load an `.mp3` (or `.wav`) file from your local machine
- Click to set a loop region (start + end point)
- Loop the region continuously with an adjustable pause between each play
- Adjust playback speed (slow down without changing pitch)
- Type your transcription in a text box alongside the player
- Export the finished transcription as a `.txt` file

### Planned — Transcription Game
- AI-powered hint system using local Whisper (no audio leaves your machine)
- Colour-coded feedback on your transcription attempts
- Partial and full hints per word or phrase
- Support for kanji, hiragana, and rōmaji input
- Session progress tracking

---

## Requirements

- Python 3.10 or 3.11
- `ffmpeg` installed on your system (see below)

### Fonts
This app bundles [DotGothic16](https://fonts.google.com/specimen/DotGothic16)
(SIL Open Font License 1.1) for full kanji/hiragana/katakana support.
The font is compiled into `resources_rc.py` — no system installation needed.

### Install ffmpeg

| OS | Command |
|---|---|
| macOS | `brew install ffmpeg` |
| Windows | `winget install ffmpeg` |
| Linux | `sudo apt install ffmpeg` |

---

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/jp-transcription-tool.git
cd jp-transcription-tool

# 2. Create and activate a virtual environment
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python main.py
```

---

## Project Structure

```
jp-transcribe/
├── main.py                 # App entry point
├── requirements.txt        # Python dependencies
├── .gitignore              # Excludes audio files and venv
├── README.md
├── LICENSE
├── app/
│   ├── player.py           # Audio playback and loop logic
│   ├── gui.py              # tkinter window and widgets
│   ├── transcriber.py      # Whisper wrapper (future)
│   └── utils.py            # Shared helpers
├── audio/                  # Local audio files — gitignored
└── exports/                # Exported transcriptions — gitignored
```

---

## Audio File Privacy

Audio files placed in `audio/` are excluded from version control by `.gitignore`. They will never be committed to the repository. The transcription feature (when added) runs fully locally via [OpenAI Whisper](https://github.com/openai/whisper) — no audio is uploaded to any server.

---

## License

MIT — see [LICENSE](LICENSE). You are free to use, modify, and distribute this software, including for commercial purposes.
