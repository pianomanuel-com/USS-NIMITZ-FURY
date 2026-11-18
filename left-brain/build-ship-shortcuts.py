#!/usr/bin/env python3
"""Build three Captain's-ship .shortcut files for Robert's iPhone (iOS 27).

Uses only verified action shapes:
- is.workflow.actions.comment / speaktext / ask / calendar.getupcomingevents / askllm
  (identifiers + param keys from clean-shortcuts DSL docs)
- Notes find+append (exact serialization from danielhopkins/apple-tools
  notes/shortcuts/build-shortcut.py, read out of working Shortcuts.sqlite rows)

Unsigned: on iPhone, enable Settings -> Apps -> Shortcuts -> "Allow Untrusted
Shortcuts", then tap the file -> Add Shortcut.
"""
import plistlib
import uuid
import pathlib

OUT = pathlib.Path("/home/hatch/workspace/your_files/shortcuts")
OUT.mkdir(parents=True, exist_ok=True)

OBJ = "\uFFFC"  # object-replacement char marking variable insertion points


def new_uuid():
    return str(uuid.uuid4()).upper()


def token_string(text, attachments):
    """attachments: list of (position:int, attachment:dict)."""
    return {
        "Value": {
            "string": text,
            "attachmentsByRange": {
                "{%d, 1}" % pos: att for pos, att in attachments
            },
        },
        "WFSerializationType": "WFTextTokenString",
    }


def action_output(ref_uuid, name):
    return {
        "Value": {"OutputUUID": ref_uuid, "Type": "ActionOutput", "OutputName": name},
        "WFSerializationType": "WFTextTokenAttachment",
    }


def comment(text):
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.comment",
        "WFWorkflowActionParameters": {
            "UUID": new_uuid(),
            "WFCommentActionText": text,
        },
    }


def speak(text=None):
    """Speak Text. No text -> speaks the action input (standard behavior)."""
    params = {"UUID": new_uuid()}
    if text is not None:
        params["WFText"] = text
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.speaktext",
        "WFWorkflowActionParameters": params,
    }


def ask(prompt):
    u = new_uuid()
    return u, {
        "WFWorkflowActionIdentifier": "is.workflow.actions.ask",
        "WFWorkflowActionParameters": {
            "UUID": u,
            "WFAskActionPrompt": prompt,
            "WFInputType": "Text",
        },
    }


def upcoming_events():
    u = new_uuid()
    return u, {
        "WFWorkflowActionIdentifier": "is.workflow.actions.calendar.getupcomingevents",
        "WFWorkflowActionParameters": {"UUID": u},
    }


def ask_llm(prompt_value):
    u = new_uuid()
    return u, {
        "WFWorkflowActionIdentifier": "is.workflow.actions.askllm",
        "WFWorkflowActionParameters": {
            "UUID": u,
            "WFLLMPrompt": prompt_value,
            "WFLLMModel": "Automatic",
        },
    }


NOTES_DESCRIPTOR_FIND = {
    "TeamIdentifier": "0000000000",
    "BundleIdentifier": "com.apple.Notes",
    "AppIntentIdentifier": "NoteEntity",
    "ActionRequiresAppInstallation": True,
    "Name": "Notes",
}
NOTES_DESCRIPTOR_APPEND = {
    "TeamIdentifier": "0000000000",
    "BundleIdentifier": "com.apple.mobilenotes",
    "AppIntentIdentifier": "AppendToNoteLinkAction",
    "Name": "Notes",
}


def find_note_by_name(name):
    u = new_uuid()
    return u, {
        "WFWorkflowActionIdentifier": "is.workflow.actions.filter.notes",
        "WFWorkflowActionParameters": {
            "UUID": u,
            "WFContentItemFilter": {
                "Value": {
                    "WFActionParameterFilterPrefix": 1,
                    "WFActionParameterFilterTemplates": [
                        {
                            "Operator": 99,
                            "Property": "Name",
                            "Removable": True,
                            "Values": {
                                "String": name,
                                "Unit": {
                                    "Value": 4,
                                    "WFSerializationType": "WFCalendarUnitSubstitutableState",
                                },
                            },
                        }
                    ],
                    "WFContentPredicateBoundedDate": False,
                },
                "WFSerializationType": "WFContentPredicateTableTemplate",
            },
            "AppIntentDescriptor": NOTES_DESCRIPTOR_FIND,
        },
    }


def append_to_note(find_uuid, text_value):
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.appendnote",
        "WFWorkflowActionParameters": {
            "UUID": new_uuid(),
            "AppIntentDescriptor": NOTES_DESCRIPTOR_APPEND,
            "WFNote": action_output(find_uuid, "Note"),
            "WFInput": text_value,
            "interpretAsMarkdown": True,
        },
    }


def envelope(actions):
    return {
        "WFWorkflowActions": actions,
        "WFWorkflowClientVersion": "3100.0.4.2",
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowIcon": {
            "WFWorkflowIconStartColor": 4274264319,
            "WFWorkflowIconGlyphNumber": 61440,
        },
        "WFWorkflowImportQuestions": [],
        "WFWorkflowTypes": [],
        "WFQuickActionSurfaces": [],
        "WFWorkflowHasOutputFallback": False,
        "WFWorkflowHasShortcutInputVariables": False,
        "WFWorkflowInputContentItemClasses": [],
        "WFWorkflowNoInputBehavior": {
            "Name": "WFWorkflowNoInputBehaviorGetClipboard",
            "Parameters": {},
        },
    }


def write_shortcut(name, actions):
    path = OUT / f"{name}.shortcut"
    path.write_bytes(plistlib.dumps(envelope(actions), fmt=plistlib.FMT_BINARY))
    # round-trip sanity check
    plistlib.loads(path.read_bytes())
    print(f"wrote {path} ({path.stat().st_size} bytes)")


# --- 1. Ship's Briefing -------------------------------------------------------
ev_uuid, ev_action = upcoming_events()
write_shortcut("Ship's Briefing", [
    comment("Morning briefing, Captain. Run via Siri or a morning automation."),
    speak("Good morning, Captain. Here is your schedule."),
    ev_action,
    speak(),  # speaks the upcoming events fed in as input
])

# --- 2. Ask the Ship (Apple Intelligence) -------------------------------------
ask_uuid, ask_action = ask("Ask the ship anything, Captain.")
prompt = token_string(OBJ, [(0, {"OutputUUID": ask_uuid, "Type": "ActionOutput",
                                 "OutputName": "Provided Input"})])
_, llm_action = ask_llm(prompt)
write_shortcut("Ask the Ship", [
    comment("Ask the ship anything — answered by Apple Intelligence, read aloud."),
    ask_action,
    llm_action,
    speak(),  # speaks the model's reply fed in as input
])

# --- 3. Ship's Log (dictate -> Notes) ----------------------------------------
log_uuid, log_ask = ask("What should I log, Captain?")
find_uuid, find_action = find_note_by_name("Ship's Log")
log_text = token_string(OBJ, [(0, {"OutputUUID": log_uuid, "Type": "ActionOutput",
                                   "OutputName": "Provided Input"})])
write_shortcut("Ship's Log", [
    comment("Dictate to Siri; it gets appended to your Ship's Log note."),
    log_ask,
    find_action,
    append_to_note(find_uuid, log_text),
])

print("done")
