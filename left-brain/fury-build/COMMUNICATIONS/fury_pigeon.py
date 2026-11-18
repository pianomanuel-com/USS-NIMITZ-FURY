"""FURY-PIGEON: carrier live pigeon between ship and shore (COMMUNICATIONS).

FURY-PIGEON carries live messages between ship and shore like a carrier
pigeon. Every message has sender, receiver, timestamp, status, and delivery
confirmation, and every message is saved to FURY_PIGEON_MESSAGES.

If delivery fails, the message is retried and marked DELAYED. It is never
lost and never deleted.

Delivery transport: by default the pigeon flies to the shore mailbox, a local
file (shore-mailbox.json) beside this module. A real shore link can be plugged
in by passing a transport callable to send(): transport(message_dict) -> bool.
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "ENGINEERING"))

from fury_core_db import (connect, save_pigeon_message, set_pigeon_status,  # noqa: E402
                          get_pigeon_message, pending_pigeon_messages)

SHORE_MAILBOX_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "shore-mailbox.json")

MAX_ATTEMPTS = 3


def default_transport(message):
    """Default transport: deliver the pigeon to the shore mailbox file."""
    mailbox = []
    if os.path.exists(SHORE_MAILBOX_PATH):
        with open(SHORE_MAILBOX_PATH, "r", encoding="utf-8") as f:
            mailbox = json.load(f)
    mailbox.append(message)
    with open(SHORE_MAILBOX_PATH, "w", encoding="utf-8") as f:
        json.dump(mailbox, f, indent=2)
    return True


def send(db=None, sender="", receiver="", body="", transport=None):
    """Send a carrier pigeon message. Returns (message_id, delivered_bool).

    The message is saved first (QUEUED), then delivery is attempted. On
    failure it is retried up to MAX_ATTEMPTS and marked DELAYED — never lost.
    """
    db = db or connect()
    transport = transport or default_transport
    message_id = save_pigeon_message(db, sender, receiver, body)
    set_pigeon_status(db, message_id, "SENT")
    message = get_pigeon_message(db, message_id)
    delivered = False
    for _attempt in range(MAX_ATTEMPTS):
        try:
            delivered = bool(transport(message))
        except Exception:
            delivered = False
        if delivered:
            break
    if delivered:
        set_pigeon_status(db, message_id, "DELIVERED", delivery_confirmed=True)
    else:
        set_pigeon_status(db, message_id, "DELAYED")
    return message_id, delivered


def confirm(db=None, message_id=None):
    """Shore-side delivery confirmation. Marks the message DELIVERED."""
    db = db or connect()
    message = get_pigeon_message(db, message_id)
    if message is None:
        raise ValueError("Unknown FURY-PIGEON message: %s" % message_id)
    set_pigeon_status(db, message_id, "DELIVERED", delivery_confirmed=True)
    return get_pigeon_message(db, message_id)


def pending(db=None):
    """Messages not yet delivered (QUEUED, SENT, DELAYED). None are lost."""
    db = db or connect()
    return pending_pigeon_messages(db)


def retry_pending(db=None, transport=None):
    """Retry every pending pigeon message once. Returns (delivered, still_pending)."""
    db = db or connect()
    transport = transport or default_transport
    delivered, still_pending = [], []
    for message in pending_pigeon_messages(db):
        try:
            ok = bool(transport(message))
        except Exception:
            ok = False
        if ok:
            set_pigeon_status(db, message["id"], "DELIVERED",
                              delivery_confirmed=True)
            delivered.append(message["id"])
        else:
            set_pigeon_status(db, message["id"], "DELAYED")
            still_pending.append(message["id"])
    return delivered, still_pending
