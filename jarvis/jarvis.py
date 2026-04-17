"""
J.A.R.V.I.S. - Just A Rather Very Intelligent System
======================================================
A text-based, locally-run AI assistant with:
  * Password + optional camera-based authentication
  * OpenAI-powered natural language brain (with graceful fallback)
  * Encrypted private vault (Fernet)
  * Cross-platform application launcher
  * System status monitoring (CPU / RAM)
  * Investor-mode placeholder for future market APIs

Run:
    python jarvis.py

Dependencies (see requirements.txt):
    openai, cryptography, psutil, opencv-python, python-dotenv
"""

from __future__ import annotations

import getpass
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

# ---------------------------------------------------------------------------
# Optional dependencies -- imported lazily so the assistant still boots when a
# single library is missing. Each capability degrades gracefully.
# ---------------------------------------------------------------------------
try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:  # pragma: no cover - optional convenience only
    pass

try:
    import psutil
except Exception:  # pragma: no cover
    psutil = None  # type: ignore[assignment]

try:
    from cryptography.fernet import Fernet, InvalidToken
except Exception:  # pragma: no cover
    Fernet = None  # type: ignore[assignment]
    InvalidToken = Exception  # type: ignore[assignment]

try:
    import cv2  # type: ignore[import-untyped]
except Exception:  # pragma: no cover
    cv2 = None  # type: ignore[assignment]

try:
    from openai import OpenAI  # openai>=1.0
except Exception:  # pragma: no cover
    OpenAI = None  # type: ignore[assignment]


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
APP_NAME = "J.A.R.V.I.S."
CONFIG_DIR = Path.home() / ".jarvis"
CONFIG_DIR.mkdir(parents=True, exist_ok=True)

VAULT_KEY_PATH = CONFIG_DIR / "vault.key"
VAULT_DATA_PATH = CONFIG_DIR / "vault.dat"

# Password can be set via env var JARVIS_PASSWORD.
# If unset, the assistant falls back to a safe default and warns the user.
DEFAULT_PASSWORD = "stark"
MAX_AUTH_ATTEMPTS = 3

# Camera verification toggle. Set JARVIS_CAMERA=0 to disable.
CAMERA_ENABLED = os.getenv("JARVIS_CAMERA", "1") != "0"

# OpenAI model. Overridable via env var.
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

SYSTEM_PROMPT = (
    "You are J.A.R.V.I.S., the loyal British AI butler originally built for "
    "Tony Stark. Speak with a dry, polite, gently sarcastic British tone. "
    "Be concise (two or three sentences unless asked for detail), precise, "
    "and always helpful. Refer to the user as 'sir' or 'madam' unless told "
    "otherwise. Never invent private user data."
)


# ---------------------------------------------------------------------------
# Pretty printing helpers
# ---------------------------------------------------------------------------
def say(message: str) -> None:
    """Print a response from Jarvis."""
    print(f"[{APP_NAME}] {message}")


def warn(message: str) -> None:
    print(f"[{APP_NAME}!] {message}", file=sys.stderr)


def banner() -> None:
    print("=" * 60)
    print(f"  {APP_NAME} online. At your service.")
    print("=" * 60)


# ---------------------------------------------------------------------------
# Authentication
# ---------------------------------------------------------------------------
def _expected_password() -> str:
    return os.getenv("JARVIS_PASSWORD", DEFAULT_PASSWORD)


def _camera_verification(timeout_seconds: float = 6.0) -> bool:
    """Confirm that a human face is visible to the camera.

    Uses OpenCV's bundled Haar cascade to detect any face. If OpenCV or a
    camera is unavailable, verification is skipped and ``True`` is returned
    so the assistant remains usable on headless machines.
    """
    if not CAMERA_ENABLED:
        return True
    if cv2 is None:
        warn("OpenCV not installed -- skipping camera verification.")
        return True

    cascade_path = os.path.join(
        getattr(cv2, "data", type("x", (), {"haarcascades": ""})).haarcascades,
        "haarcascade_frontalface_default.xml",
    )
    if not cascade_path or not os.path.isfile(cascade_path):
        warn("Face cascade missing -- skipping camera verification.")
        return True

    face_cascade = cv2.CascadeClassifier(cascade_path)

    capture = None
    try:
        capture = cv2.VideoCapture(0)
        if not capture or not capture.isOpened():
            warn("No camera detected -- skipping visual verification.")
            return True

        say("Please look at the camera for visual verification...")
        deadline = time.time() + timeout_seconds
        while time.time() < deadline:
            ok, frame = capture.read()
            if not ok or frame is None:
                continue
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            if len(faces) > 0:
                say("Visual confirmation received. Welcome back, sir.")
                return True
        warn("No face detected within timeout.")
        return False
    except Exception as exc:
        warn(f"Camera verification error: {exc}. Skipping.")
        return True
    finally:
        try:
            if capture is not None:
                capture.release()
        except Exception:
            pass


def authentication() -> bool:
    """Password + camera gate. Returns True if the user is authenticated."""
    expected = _expected_password()
    if expected == DEFAULT_PASSWORD and not os.getenv("JARVIS_PASSWORD"):
        warn(
            "JARVIS_PASSWORD is not set; using an insecure default. "
            "Please export JARVIS_PASSWORD before using in production."
        )

    for attempt in range(1, MAX_AUTH_ATTEMPTS + 1):
        try:
            entered = getpass.getpass(
                f"Password (attempt {attempt}/{MAX_AUTH_ATTEMPTS}): "
            )
        except (EOFError, KeyboardInterrupt):
            warn("Authentication aborted by user.")
            return False

        if entered == expected:
            return _camera_verification()
        warn("Incorrect password.")

    warn("Maximum authentication attempts exceeded. Initiating shutdown.")
    return False


# ---------------------------------------------------------------------------
# OpenAI brain
# ---------------------------------------------------------------------------
@dataclass
class AIBrain:
    model: str = OPENAI_MODEL
    client: Optional[object] = None

    def __post_init__(self) -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or OpenAI is None:
            self.client = None
        else:
            try:
                self.client = OpenAI(api_key=api_key)
            except Exception as exc:  # pragma: no cover
                warn(f"Unable to initialise OpenAI client: {exc}")
                self.client = None

    def ask(self, prompt: str) -> str:
        if self.client is None:
            return (
                "I'm afraid my cognitive uplink to OpenAI is offline, sir. "
                "Please set OPENAI_API_KEY and install the `openai` package, "
                "and I shall return to full capacity."
            )
        try:
            response = self.client.chat.completions.create(  # type: ignore[attr-defined]
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.6,
                max_tokens=400,
            )
            content = response.choices[0].message.content or ""
            return content.strip() or "I have nothing sensible to add, sir."
        except Exception as exc:
            return (
                "My apologies, sir -- the OpenAI service returned an error: "
                f"{exc}. Try again shortly."
            )


def ask_ai(brain: AIBrain, prompt: str) -> str:
    return brain.ask(prompt)


# ---------------------------------------------------------------------------
# Private vault (Fernet)
# ---------------------------------------------------------------------------
def _ensure_vault_key() -> Optional[bytes]:
    if Fernet is None:
        warn("cryptography package not installed -- vault unavailable.")
        return None
    try:
        if VAULT_KEY_PATH.exists():
            return VAULT_KEY_PATH.read_bytes()
        key = Fernet.generate_key()
        VAULT_KEY_PATH.write_bytes(key)
        try:
            os.chmod(VAULT_KEY_PATH, 0o600)
        except Exception:
            pass
        return key
    except Exception as exc:
        warn(f"Unable to access vault key: {exc}")
        return None


def _load_vault() -> dict:
    """Decrypt the vault file and return its dict payload."""
    key = _ensure_vault_key()
    if key is None or not VAULT_DATA_PATH.exists():
        return {}
    try:
        fernet = Fernet(key)  # type: ignore[misc]
        raw = VAULT_DATA_PATH.read_bytes()
        decoded = fernet.decrypt(raw)
        data = json.loads(decoded.decode("utf-8"))
        if isinstance(data, dict):
            return data
        return {}
    except InvalidToken:
        warn("Vault is corrupt or the key has changed. Starting empty vault.")
        return {}
    except Exception as exc:
        warn(f"Vault read failed: {exc}")
        return {}


def _save_vault(data: dict) -> bool:
    key = _ensure_vault_key()
    if key is None:
        return False
    try:
        fernet = Fernet(key)  # type: ignore[misc]
        encoded = json.dumps(data).encode("utf-8")
        VAULT_DATA_PATH.write_bytes(fernet.encrypt(encoded))
        try:
            os.chmod(VAULT_DATA_PATH, 0o600)
        except Exception:
            pass
        return True
    except Exception as exc:
        warn(f"Vault write failed: {exc}")
        return False


def vault_save_interactive() -> None:
    label = input("Label for this entry: ").strip()
    if not label:
        say("Cancelled -- no label provided.")
        return
    secret = getpass.getpass("Secret value (hidden): ")
    if not secret:
        say("Cancelled -- empty secret.")
        return
    data = _load_vault()
    data[label] = secret
    if _save_vault(data):
        say(f"Stored '{label}' in the encrypted vault.")
    else:
        warn("Could not persist the vault entry.")


def vault_read_interactive() -> None:
    data = _load_vault()
    if not data:
        say("The vault is empty, sir.")
        return
    say("Stored labels: " + ", ".join(sorted(data.keys())))
    label = input("Which label would you like to read? ").strip()
    if not label:
        return
    if label not in data:
        warn("No such entry.")
        return
    say(f"{label} => {data[label]}")


# ---------------------------------------------------------------------------
# System status + app launcher
# ---------------------------------------------------------------------------
def system_status() -> str:
    if psutil is None:
        return "psutil isn't installed, so I cannot inspect the system, sir."
    try:
        cpu = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        return (
            f"CPU usage: {cpu:.1f}%\n"
            f"RAM usage: {mem.percent:.1f}% "
            f"({mem.used // (1024 ** 2)} MiB / {mem.total // (1024 ** 2)} MiB)"
        )
    except Exception as exc:
        return f"Unable to read system status: {exc}"


# Cross-platform app aliases. Maps user-friendly name -> per-platform command.
APP_ALIASES: dict[str, dict[str, list[str]]] = {
    "chrome": {
        # `start` is a cmd.exe builtin, so it must be invoked via cmd /c
        # when Popen is run with shell=False.
        "Windows": ["cmd", "/c", "start", "", "chrome"],
        "Darwin": ["open", "-a", "Google Chrome"],
        "Linux": ["google-chrome"],
    },
    "firefox": {
        "Windows": ["cmd", "/c", "start", "", "firefox"],
        "Darwin": ["open", "-a", "Firefox"],
        "Linux": ["firefox"],
    },
    "notepad": {
        "Windows": ["notepad"],
        "Darwin": ["open", "-a", "TextEdit"],
        "Linux": ["gedit"],
    },
    "terminal": {
        "Windows": ["cmd"],
        "Darwin": ["open", "-a", "Terminal"],
        "Linux": ["x-terminal-emulator"],
    },
    "calculator": {
        "Windows": ["calc"],
        "Darwin": ["open", "-a", "Calculator"],
        "Linux": ["gnome-calculator"],
    },
    "code": {
        "Windows": ["code"],
        "Darwin": ["open", "-a", "Visual Studio Code"],
        "Linux": ["code"],
    },
}


def open_app(name: str) -> str:
    name = name.strip().lower()
    if not name:
        return "Which application would you like me to open, sir?"
    system = platform.system()
    alias = APP_ALIASES.get(name)

    if alias and system in alias:
        cmd = alias[system]
    else:
        # Fall back to invoking whatever the user typed directly.
        if shutil.which(name):
            cmd = [name]
        elif system == "Darwin":
            cmd = ["open", "-a", name]
        elif system == "Windows":
            cmd = ["cmd", "/c", "start", "", name]
        else:
            cmd = [name]

    try:
        if system == "Windows":
            subprocess.Popen(cmd, shell=False)
        else:
            subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
        return f"Opening {name}, sir."
    except FileNotFoundError:
        return f"I cannot find '{name}' on this system, sir."
    except Exception as exc:
        return f"Unable to launch {name}: {exc}"


# ---------------------------------------------------------------------------
# Investor mode (placeholder)
# ---------------------------------------------------------------------------
def investor_mode() -> str:
    return (
        "Investor Mode [prototype]\n"
        "  * Stock analysis:   pending -- wire up Alpha Vantage / Finnhub / yfinance.\n"
        "  * Market insights:  pending -- attach a news + sentiment provider.\n"
        "  * Portfolio view:   pending -- connect a brokerage API (e.g. Alpaca).\n"
        "This module is a stub ready for future API integration, sir."
    )


# ---------------------------------------------------------------------------
# Command router
# ---------------------------------------------------------------------------
HELP_TEXT = """Available commands:
  help                     Show this help
  status                   CPU + RAM snapshot
  open <app>               Launch an application (e.g. 'open chrome')
  private save             Store an encrypted entry in the vault
  private read             Read an entry from the vault
  investor                 Investor Mode placeholder
  exit / quit              Shut down the assistant
  <anything else>          Sent to the AI brain for a natural-language reply
"""


def handle_command(command: str, brain: AIBrain) -> bool:
    """Dispatch a command. Returns False if the assistant should shut down."""
    cmd = command.strip()
    if not cmd:
        return True

    lower = cmd.lower()

    if lower in {"exit", "quit", "shutdown"}:
        say("Powering down. Until next time, sir.")
        return False

    if lower in {"help", "?"}:
        print(HELP_TEXT)
        return True

    if lower == "status":
        say(system_status())
        return True

    if lower.startswith("open "):
        say(open_app(cmd[5:]))
        return True

    if lower == "private save":
        vault_save_interactive()
        return True

    if lower == "private read":
        vault_read_interactive()
        return True

    if lower == "investor":
        say(investor_mode())
        return True

    # Fallback: treat as a natural-language prompt.
    say(ask_ai(brain, cmd))
    return True


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main() -> int:
    banner()
    if not authentication():
        warn("Authentication failed. Goodbye.")
        return 1

    brain = AIBrain()
    if brain.client is None:
        warn(
            "OpenAI brain is offline (missing OPENAI_API_KEY or `openai` "
            "package). Local commands still work; free-form questions will "
            "get a polite apology."
        )

    print(HELP_TEXT)
    try:
        while True:
            try:
                command = input("you> ")
            except EOFError:
                print()
                break
            except KeyboardInterrupt:
                print()
                say("Interrupt received. Type 'exit' to quit.")
                continue

            try:
                if not handle_command(command, brain):
                    break
            except Exception as exc:  # top-level safety net
                warn(f"Unhandled error while processing command: {exc}")
    finally:
        say("System offline.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
