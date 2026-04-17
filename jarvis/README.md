# J.A.R.V.I.S. — Local AI Assistant

A text-based, locally-run, JARVIS-style assistant. One file, no framework,
stable and runnable immediately.

## Features

- **Text CLI** — continuous read-eval-print loop (no speech recognition).
- **AI Brain** — OpenAI API with a British, dryly-sarcastic butler persona
  and graceful fallback when offline.
- **Security** — password gate (3 attempts) + optional OpenCV face-presence
  check. Fails safe and exits on authentication failure.
- **Private Vault** — Fernet-encrypted local store with persistent key at
  `~/.jarvis/vault.key` and ciphertext at `~/.jarvis/vault.dat`.
- **System Automation** — CPU/RAM snapshot via `psutil`, cross-platform app
  launcher (`open chrome`, `open code`, …).
- **Investor Mode** — placeholder ready for Alpha Vantage / Finnhub / yfinance.

## Install

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Setup

Set these environment variables (or put them in a `.env` file alongside
`jarvis.py`):

| Variable          | Purpose                                    | Default        |
| ----------------- | ------------------------------------------ | -------------- |
| `OPENAI_API_KEY`  | Enables the AI brain                       | *(required)*   |
| `OPENAI_MODEL`    | OpenAI chat model                          | `gpt-4o-mini` |
| `JARVIS_PASSWORD` | Login password                             | `stark` (warn) |
| `JARVIS_CAMERA`   | Set to `0` to disable face verification    | `1`            |

```bash
export OPENAI_API_KEY="sk-..."
export JARVIS_PASSWORD="your-strong-password"
python jarvis.py
```

## Example commands

```
help
status
open chrome
open code
private save
private read
investor
What's the weather like on Mars today?
exit
```

## Future upgrades

1. **Voice I/O** — add `speech_recognition` + `pyttsx3` / ElevenLabs TTS.
2. **Face recognition** (not just detection) — swap Haar cascade for
   `face_recognition` / DeepFace and enrol known users.
3. **Investor Mode** — wire up Alpha Vantage, Finnhub, yfinance, plus a news
   + sentiment feed (NewsAPI, FinBERT).
4. **Home automation** — Home Assistant / MQTT / Philips Hue bridge.
5. **Memory** — persistent conversation history with embeddings + RAG so
   JARVIS remembers past sessions.
6. **Plugin system** — drop-in Python modules auto-registered as commands.
7. **Hotword / tray app** — systray icon, global hotkey, background service.
8. **Secrets hardening** — replace password file with OS keyring
   (`keyring` package) and derive the vault key from the password via PBKDF2.
```
