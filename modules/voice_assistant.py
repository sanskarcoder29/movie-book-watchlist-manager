"""Optional offline text-to-speech support for the watchlist application.

The application remains fully usable when voice assistance is disabled or
when pyttsx3 cannot initialise. On Windows, pyttsx3 uses the SAPI5 driver.
"""

import builtins
import sys

_engine = None
_voice_enabled = False


def initialize_voice_assistant(rate=175, volume=1.0):
    """Initialise the speech engine. Return True when it is ready."""
    global _engine, _voice_enabled

    try:
        import pyttsx3

        if sys.platform.startswith("win"):
            _engine = pyttsx3.init(driverName="sapi5")
        else:
            _engine = pyttsx3.init()

        _engine.setProperty("rate", rate)
        _engine.setProperty("volume", max(0.0, min(1.0, volume)))
        _voice_enabled = True
        return True

    except Exception as error:
        _engine = None
        _voice_enabled = False
        builtins.print("Voice assistance could not be initialized:", error)
        return False


def speak(text):
    """Speak text when voice assistance is enabled."""
    global _engine, _voice_enabled

    if not _voice_enabled or _engine is None:
        return

    message = str(text).strip()
    if not message:
        return

    try:
        _engine.say(message)
        _engine.runAndWait()
    except Exception as error:
        try:
            _engine.stop()
        except Exception:
            pass

        _engine = None
        _voice_enabled = False
        builtins.print(
            "Voice output stopped because of an error. "
            "The application will continue in text-only mode.",
            error,
        )


def voice_print(*values, sep=" ", end="\n", file=None, flush=False):
    """Print normally and also speak console output when voice is enabled."""
    builtins.print(*values, sep=sep, end=end, file=file, flush=flush)

    # Only speak normal console output, not text redirected to another file.
    if file is None or file is sys.stdout:
        message = sep.join(str(value) for value in values).strip()
        if message:
            speak(message)


def voice_input(prompt=""):
    """Display and speak an input prompt, then read the user's response."""
    if prompt:
        builtins.print(prompt, end="", flush=True)
        speak(prompt)
    return builtins.input()


def stop_voice_assistant():
    """Stop any remaining speech and release the engine reference."""
    global _engine, _voice_enabled

    if _engine is not None:
        try:
            _engine.stop()
        except Exception:
            pass

    _engine = None
    _voice_enabled = False
