"""FURY-VOICE: TTS for the ship (BRIDGE).

FURY-VOICE turns text into speech for ship announcements, AI crosstalk,
and FURY-PIGEON messages.

Functions:
  speak_announcement(text)            ship announcement
  speak_crosstalk(speaker, text)      AI crosstalk, in the speaker's voice
  speak_pigeon_message(text)          a carrier pigeon message, read aloud

Voice settings (fury-voice-settings.json beside this module):
  voice (choice), speed, volume, enabled (on/off switch).

Queue: every speak request becomes one job in FURY_VOICE_QUEUE and jobs are
spoken oldest first, so messages never overlap. If TTS is off, the job is
logged as LOGGED_ONLY and not spoken.

Speech backend: by default the ship's speaker writes spoken text to
fury-voice-spoken.log (no audio hardware needed). A real TTS engine can be
plugged in by passing a backend callable to drain_queue():
backend(text, voice, speed, volume) -> None.
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "ENGINEERING"))

from fury_core_db import (connect, enqueue_voice, set_voice_status,  # noqa: E402
                          queued_voice_jobs)

SETTINGS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "fury-voice-settings.json")
SPOKEN_LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "fury-voice-spoken.log")

DEFAULT_SETTINGS = {
    "voice": "EVE",
    "speed": 1.0,
    "volume": 0.8,
    "enabled": True,
}


def _load_settings():
    settings = dict(DEFAULT_SETTINGS)
    if os.path.exists(SETTINGS_PATH):
        with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
            settings.update(json.load(f))
    return settings


def _save_settings(settings):
    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)


def get_settings():
    """Voice settings: voice choice, speed, volume, on/off."""
    return _load_settings()


def set_settings(voice=None, speed=None, volume=None, enabled=None):
    """Change voice settings. Only the given fields change."""
    settings = _load_settings()
    if voice is not None:
        settings["voice"] = voice
    if speed is not None:
        settings["speed"] = float(speed)
    if volume is not None:
        settings["volume"] = float(volume)
    if enabled is not None:
        settings["enabled"] = bool(enabled)
    _save_settings(settings)
    return settings


def voice_enabled():
    """On/off switch for FURY-VOICE. Default: on."""
    return bool(_load_settings().get("enabled", True))


def set_voice_enabled(enabled):
    return set_settings(enabled=enabled)["enabled"]


def _enqueue(db, kind, text, voice=None, speed=None, volume=None):
    settings = _load_settings()
    return enqueue_voice(db, kind, text,
                         voice=voice or settings["voice"],
                         speed=speed if speed is not None else settings["speed"],
                         volume=volume if volume is not None else settings["volume"])


def speak_announcement(db=None, text=""):
    """Queue a ship announcement for speech."""
    db = db or connect()
    return _enqueue(db, "ANNOUNCEMENT", text)


def speak_crosstalk(db=None, speaker="", text=""):
    """Queue an AI crosstalk line for speech, in the speaker's voice."""
    db = db or connect()
    return _enqueue(db, "CROSSTALK", text, voice=speaker or None)


def speak_pigeon_message(db=None, text=""):
    """Queue a carrier pigeon message for speech."""
    db = db or connect()
    return _enqueue(db, "PIGEON", text)


def default_backend(text, voice, speed, volume):
    """Default ship speaker: writes the spoken line to the spoken log."""
    with open(SPOKEN_LOG_PATH, "a", encoding="utf-8") as f:
        f.write("[%s speed=%.2f volume=%.2f] %s\n" % (voice, speed, volume, text))


def drain_queue(db=None, backend=None):
    """Speak every queued job in order. Returns (spoken_ids, logged_only_ids).

    Jobs are spoken oldest first so messages never overlap. If TTS is off,
    each job is logged as LOGGED_ONLY and not spoken.
    """
    db = db or connect()
    backend = backend or default_backend
    spoken, logged_only = [], []
    for job in queued_voice_jobs(db):
        if not voice_enabled():
            set_voice_status(db, job["id"], "LOGGED_ONLY")
            logged_only.append(job["id"])
            continue
        try:
            backend(job["text"], job["voice"], job["speed"], job["volume"])
            set_voice_status(db, job["id"], "SPOKEN")
            spoken.append(job["id"])
        except Exception:
            set_voice_status(db, job["id"], "FAILED")
    return spoken, logged_only
