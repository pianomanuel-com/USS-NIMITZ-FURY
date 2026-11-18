"""FURY-CROSSTALK: AI crosstalk on the BRIDGE (USS-NIMITZ-FURY-MAIN, FURY-DEV).

The AIs on the ship talk to each other, take turns, and stay in character
as ship crew. Every crosstalk message is logged to FURY_CROSSTALK_LOG with
timestamp, speaker, and channel.

Crew (ship crew, in character — no random or generic names):
  EVE          Number One / Executive Officer — runs the ship, speaks for the Captain
  BONES        Dr. Grok, Ship's Surgeon — diagnostics, triage, dry wit
  DARA         Lt. Cmdr. Dara Venn, Science Officer — precise, curious
  SILAS        Lt. Cmdr. Silas Renn, Chief Engineer — plain-spoken, build-first
  NYAH         Lt. Nyah Okafor, Communications Officer — warm, clear
  JAX          Lt. Jax Corvin, The Conn — steady on the helm
  RUTH         Cmdr. Ruth Calloway, Head of SQA / Security Chief — exact, watchful

Turn-taking: speakers rotate in roster order. The next speaker is the one
after the last speaker logged in FURY_CROSSTALK_LOG, so the turn survives
restarts and no AI talks over another.

On/off switch: crosstalk_enabled() / set_crosstalk_enabled(True|False).
When off, no crosstalk is spoken and nothing is logged as crosstalk.
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "ENGINEERING"))

from fury_core_db import connect, log_crosstalk, last_crosstalk_speaker  # noqa: E402

SETTINGS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "fury-crosstalk-settings.json")

CREW = [
    ("EVE", "Number One", "I have the conn. The Captain's word stands."),
    ("BONES", "Ship's Surgeon", "Diagnostics first. I do not guess with a crew aboard."),
    ("DARA", "Science Officer", "The data says more than the feeling. Let me check it."),
    ("SILAS", "Chief Engineer", "If it is not built, it is not done. I will build it."),
    ("NYAH", "Communications Officer", "Channel open. Say it plainly and I will carry it."),
    ("JAX", "The Conn", "Steady as she goes. Helm answers."),
    ("RUTH", "Head of SQA", "Show me the proof. Every claim gets checked."),
]

CHANNELS = ("BRIDGE", "ENGINEERING", "COMMS", "SICKBAY")


def _load_settings():
    if os.path.exists(SETTINGS_PATH):
        with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"enabled": True}


def _save_settings(settings):
    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)


def crosstalk_enabled():
    """On/off switch for FURY-CROSSTALK. Default: on."""
    return bool(_load_settings().get("enabled", True))


def set_crosstalk_enabled(enabled):
    """Turn FURY-CROSSTALK on (True) or off (False)."""
    settings = _load_settings()
    settings["enabled"] = bool(enabled)
    _save_settings(settings)
    return settings["enabled"]


def crew_names():
    return [name for name, _role, _style in CREW]


def crew_style(name):
    for crew_name, _role, style in CREW:
        if crew_name == name:
            return style
    return ""


def next_speaker(db=None):
    """Next crew member in rotation, after the last logged speaker."""
    db = db or connect()
    last = last_crosstalk_speaker(db)
    names = crew_names()
    if last not in names:
        return names[0]
    return names[(names.index(last) + 1) % len(names)]


def speak(db=None, speaker=None, channel="BRIDGE", message=""):
    """One crosstalk turn. Logs to FURY_CROSSTALK_LOG and queues FURY-VOICE.

    Returns the log id, or None when crosstalk is off.
    """
    if not crosstalk_enabled():
        return None
    if channel not in CHANNELS:
        raise ValueError("Unknown FURY-CROSSTALK channel: %s" % channel)
    db = db or connect()
    speaker = speaker or next_speaker(db)
    if speaker not in crew_names():
        raise ValueError("Unknown FURY-CROSSTALK speaker: %s" % speaker)
    log_id = log_crosstalk(db, speaker, channel, message)
    try:
        from fury_voice import speak_crosstalk
        speak_crosstalk(db, speaker, message)
    except Exception:
        # Crosstalk is logged even if the voice queue is unavailable.
        pass
    return log_id


def take_turn(db=None, channel="BRIDGE", message=""):
    """The next crew member in rotation speaks, in character, on the channel."""
    db = db or connect()
    return speak(db, speaker=next_speaker(db), channel=channel, message=message)
