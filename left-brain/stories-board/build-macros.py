#!/usr/bin/env python3
"""
build-macros.py — convert conversation user stories into ship's-system macros.

Input : conversation-stories-draft-2026-10-21.json (601 story records)
Output: conversation-macros-2026-10-21.json (601 macro records, same order)

Deterministic: pure rule-based transforms, no randomness, no network.
Grounding rule: names, steps, inputs and outputs are derived ONLY from each
story's title + description text. The only additions are two documented
frame steps for procedures (confirm scope / verify-and-report), the
standard operating frame visible across the source records themselves,
and a log/file frame for records. No tools, people, or outcomes are
invented beyond what the record states.

Kind rules:
  - "procedure": the episode is a repeatable operation (backup, dedupe,
    import, build, test, send, schedule, audit, ...).
  - "record":    a one-time life event, fact, declaration, or person note
    that cannot honestly be a procedure; steps are a recap checklist.
Classification is keyword scoring (see PROC_/REC_ tables); ties and
zero-scores fall back to "record" (the honest default).
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "conversation-stories-draft-2026-10-21.json"
OUT = HERE / "conversation-macros-2026-10-21.json"

# ---------------------------------------------------------------- verb forms
# third-person / past forms seen in this corpus -> base (imperative) form
VERB_FORMS = {
    "names": "name", "named": "name", "made": "make", "makes": "make",
    "gave": "give", "gives": "give", "set": "set", "sets": "set",
    "ordered": "order", "orders": "order", "asked": "ask", "asks": "ask",
    "confirmed": "confirm", "confirms": "confirm", "created": "create",
    "creates": "create", "built": "build", "builds": "build",
    "fixed": "fix", "fixes": "fix", "sent": "send", "sends": "send",
    "wrote": "write", "writes": "write", "approved": "approve",
    "approves": "approve", "declined": "decline", "declines": "decline",
    "defined": "define", "defines": "define", "designated": "designate",
    "granted": "grant", "grants": "grant", "restored": "restore",
    "restores": "restore", "deleted": "delete", "deletes": "delete",
    "merged": "merge", "merges": "merge", "delivered": "deliver",
    "delivers": "deliver", "completed": "complete", "completes": "complete",
    "verified": "verify", "verifies": "verify", "filed": "file",
    "files": "file", "posted": "post", "posts": "post",
    "generated": "generate", "generates": "generate", "drafted": "draft",
    "drafts": "draft", "shared": "share", "shares": "share",
    "presented": "present", "presents": "present", "launched": "launch",
    "treated": "treat", "directed": "direct", "directs": "direct",
    "ran": "run", "runs": "run", "began": "begin", "started": "start",
    "starts": "start", "kept": "keep", "keeps": "keep", "left": "leave",
    "took": "take", "takes": "take", "chose": "choose", "chooses": "choose",
    "turned": "turn", "played": "play", "plays": "play", "held": "hold",
    "holds": "hold", "moved": "move", "moves": "move", "added": "add",
    "adds": "add", "removed": "remove", "removes": "remove",
    "updated": "update", "updates": "update", "checked": "check",
    "checks": "check", "reviewed": "review", "reviews": "review",
    "opened": "open", "opens": "open", "closed": "close",
    "stopped": "stop", "stops": "stop", "found": "find", "finds": "find",
    "read": "read", "reads": "read", "told": "tell", "tells": "tell",
    "said": "say", "says": "say", "wanted": "want", "wants": "want",
    "needed": "need", "needs": "need", "offered": "offer",
    "accepted": "accept", "rejected": "reject", "signed": "sign",
    "joined": "join", "joins": "join", "became": "become",
    "becomes": "become", "was": "be", "were": "be", "is": "be",
    "has": "have", "had": "have", "does": "do", "did": "do",
    "went": "go", "goes": "go", "came": "come", "comes": "come",
    "saw": "see", "sees": "see", "got": "get", "gets": "get",
    "put": "put", "paid": "pay", "pays": "pay", "spoke": "speak",
    "speaks": "speak", "met": "meet", "meets": "meet", "led": "lead",
    "leads": "lead", "taught": "teach", "gave": "give",
    "brought": "bring", "brings": "bring", "showed": "show",
    "shows": "show", "called": "call", "calls": "call",
    "booked": "book", "books": "book", "planned": "plan",
    "plans": "plan", "arranged": "arrange", "prepared": "prepare",
    "prepares": "prepare", "installed": "install", "imported": "import",
    "imports": "import", "exported": "export", "exports": "export",
    "uploaded": "upload", "uploads": "upload", "downloaded": "download",
    "synced": "sync", "syncs": "sync", "backed": "back up",
    "rotated": "rotate", "audited": "audit", "audits": "audit",
    "scanned": "scan", "scans": "scan", "searched": "search",
    "searches": "search", "tested": "test", "tests": "test",
    "deployed": "deploy", "deploys": "deploy", "published": "publish",
    "publishes": "publish", "archived": "archive", "encrypted": "encrypt",
    "mirrored": "mirror", "scheduled": "schedule", "schedules": "schedule",
    "researched": "research", "surveyed": "survey", "inventoried": "inventory",
    "normalized": "normalize", "provisioned": "provision",
    "converted": "convert", "converts": "convert", "recorded": "record",
    "records": "record", "logged": "log", "logs": "log",
    "organized": "organize", "organizes": "organize", "cleaned": "clean",
    "cleans": "clean", "flagged": "flag", "noted": "note",
    "marked": "mark", "marks": "mark", "listed": "list", "lists": "list",
    "counted": "count", "pulled": "pull", "pulls": "pull",
    "pushed": "push", "pushes": "push", "cloned": "clone",
    "agreed": "agree", "decided": "decide", "announced": "announce",
    "reported": "report", "reports": "report", "explained": "explain",
    "described": "describe", "stated": "state", "affirmed": "affirm",
    "promoted": "promote", "authorized": "authorize",
    "established": "establish", "maintained": "maintain",
    "continued": "continue", "resumed": "resume", "retried": "retry",
    "replaced": "replace", "rebuilt": "rebuild", "repaired": "repair",
    "recovered": "recover", "protected": "protect", "secured": "secure",
}

def base_verb(word):
    """Map a verb form to its base form; conservative suffix fallback."""
    w = word.lower()
    if w in VERB_FORMS:
        return VERB_FORMS[w]
    if w.endswith("ied") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith("ing") and len(w) > 5:
        return w[:-3]
    return w  # leave unchanged rather than guess

SUBJECTS = ("robert manuel", "robert", "eve", "the captain", "captain",
            "he", "she")

BASE_VERBS = set(VERB_FORMS.values())

def imperativize(text, allow_trailing=True):
    """Turn a statement into an imperative-ish step/name, deterministically.

    Rules, in order:
      N1 trailing participle (titles only): 'Secret Room database built'
           -> 'Build Secret Room database'
      N2 leading subject+verb:  'Robert names his assistant' -> 'Name his assistant'
      N3 leading verb form:     'Created the board' -> 'Create the board';
           a title already starting with a base verb is used as-is.
      N0 otherwise: return text unchanged.
    Steps call this with allow_trailing=False so prose sentences are never
    mangled by the title-oriented N1 rule.
    """
    t = " ".join(text.strip().rstrip(".").split())
    if not t:
        return t
    words = t.split(" ")
    low = [w.lower().strip(",;:") for w in words]
    # N1: trailing participle from the verb table (past forms only)
    last = low[-1]
    if allow_trailing and last in VERB_FORMS and (last.endswith("ed") or last in
                               ("made", "set", "sent", "built", "left",
                                "kept", "ran", "took", "chose", "held",
                                "wrote", "gave", "found", "read", "told",
                                "said", "met", "led", "put", "paid", "got",
                                "went", "came", "saw", "did", "had", "was")):
        rest = " ".join(words[:-1])
        return f"{VERB_FORMS[last].capitalize()} {rest}".strip()
    # N2: leading subject + verb
    for subj in SUBJECTS:
        sp = subj.split(" ")
        if [w.lower() for w in words[:len(sp)]] == sp and len(words) > len(sp):
            nxt = words[len(sp)].lower().strip(",;:")
            if nxt in VERB_FORMS or nxt.endswith(("s", "ed")):
                rest = " ".join(words[len(sp) + 1:])
                return f"{base_verb(nxt).capitalize()} {rest}".strip()
    # N3: leading verb form, or already a base (imperative) verb
    if low[0] in VERB_FORMS:
        rest = " ".join(words[1:])
        return f"{VERB_FORMS[low[0]].capitalize()} {rest}".strip()
    if low[0] in BASE_VERBS:
        return t[0].upper() + t[1:]
    return t

# ------------------------------------------------------------- kind scoring
PROC_STRONG = ["backup", "back up", "restore", "dedupe", "duplicate",
               "import", "export", "encrypt", "mirror", "deploy", "sync"]
PROC_WORDS = ["build", "built", "create", "created", "test", "delete",
              "update", "configure", "schedule", "monitor", "audit",
              "scan", "upload", "download", "draft", "sent", "send",
              "email", "calendar", "contacts", "database", "jira",
              "github", "repo", "script", "folder", "archive", "cleanup",
              "clean", "sweep", "survey", "verify", "verified", "install",
              "provision", "rotation", "credential", "password", "security",
              "site", "page", "board", "story", "stories", "tts", "audio",
              "video", "file", "merge", "merged", "check", "review",
              "research", "index", "search", "pull", "book", "letter",
              "document", "report", "log", "inventory", "normalize",
              "convert", "organize", "publish", "post", "posted"]
REC_STRONG = ["wife", "daughter", "father", "mother", "brother", "family",
              "died", "death", "funeral", "memorial", "mourning", "born",
              "married", "childhood", "high school", "girlfriend",
              "panic attack", "timeline of joy", "turned 60", "birthday",
              "neighbor", "benefactor", "cosmology", "belief", "believes"]
REC_WORDS = ["played the organ", "played piano", "sang", "concert",
             "church", "doctor", "hospital visit", "remembers",
             "remembered", "memory of", "named in his", "his words",
             "stated his", "childhood", "era", "grew up", "raised",
             "person page", "introduced", " mourning", "grief"]

def score(text, words, weight):
    t = " " + text.lower() + " "
    return sum(weight for w in words if w in t)

# Decisive operational markers when they appear in the TITLE itself.
TITLE_OPS = ["delete", "trashed", "emptied", "restyled", "built", "created",
             "generated", "filed", "merged", "posted", "delivered",
             "restored", "renamed", "rebuilt", "imported", "exported",
             "uploaded", "downloaded", "synced", "reset", "opened",
             "drafted", "installed", "archived", "converted"]

def classify(title, desc):
    """Score with title evidence weighted double, then apply overrides:
    security incident > strong life marker in title > decisive title op >
    raw scores. Ties and zero-scores fall back to 'record'."""
    p = (2 * (score(title, PROC_STRONG, 2) + score(title, PROC_WORDS, 1))
         + score(desc, PROC_STRONG, 2) + score(desc, PROC_WORDS, 1))
    r = (2 * (score(title, REC_STRONG, 3) + score(title, REC_WORDS, 1))
         + score(desc, REC_STRONG, 3) + score(desc, REC_WORDS, 1))
    text = f"{title}. {desc}".lower()
    tl = title.lower()
    # Title overrides use word boundaries: substring matching false-fires
    # ('born' inside 'stubborn', 'died' inside 'studied').
    def title_has(words):
        return any(re.search(r"\b" + re.escape(w) + r"\b", tl) for w in words)
    if "exposed" in text or "revoke" in text or "rotate" in text:
        p += 4  # security incidents are runnable procedures (respond/revoke)
        return "procedure", p, r
    if title_has(REC_STRONG):
        return "record", p, r
    if title_has(TITLE_OPS):
        return "procedure", p, r
    if p > r:
        return "procedure", p, r
    return "record", p, r

# ------------------------------------------------------------------ trigger
SCHED_RE = re.compile(r"\b(daily|weekly|hourly|nightly|cron|recurring|"
                      r"every (day|week|morning|monday|night)|scheduled|"
                      r"standup|reminder)\b", re.I)
EVENT_RE = re.compile(r"\b(alert|detected|expir\w+|dropped|drop|exposed|"
                      r"breach|incident|failure|failed|flagged|locked|"
                      r"when .{0,40} (arrives|fails|changes))\b", re.I)

def trigger_for(kind, title, desc):
    text = f"{title}. {desc}"
    if kind == "record":
        return "On occurrence — logged when the event happens; not a runnable procedure"
    if SCHED_RE.search(text):
        return "Schedule — recurring, per the cadence named in the record"
    if EVENT_RE.search(text):
        return "Event — when the condition named in the record occurs"
    return "Manual — run on the Captain's order"

# -------------------------------------------------------------- inputs/outputs
ENTITIES = [
    (r"\bcontacts?\b", "Contact records in scope",
     "Contact records updated and verified"),
    (r"\bbackup\b", "The most recent verified backup artifact for the data in scope",
     "Backup verified in place before any change"),
    (r"\b(calendar|event|meeting|standup)\b", "The calendar and event details in scope",
     "Calendar state updated as recorded"),
    (r"\b(email|inbox|gmail|outlook|letter|draft)\b", "The mailbox / message thread in scope",
     "Message sent or draft saved, per the Captain's direction"),
    (r"\b(jira|issue|ticket|story|stories|board)\b", "The Jira project / story records in scope",
     "Story records created or updated"),
    (r"\b(github|repo|repository|branch|pull request|pr)\b", "The repository and branch in scope",
     "Repository state updated; commit or PR reference recorded"),
    (r"\b(database|db|sqlite|index)\b", "The database file in scope",
     "Database updated and integrity-checked"),
    (r"\b(drive|folder|file|directory|mirror|onedrive|icloud)\b",
     "The source files/folders in scope", "Files in place at the destination, verified"),
    (r"\b(tts|audio|voice|podcast)\b", "The script text and the chosen voice",
     "Audio file produced and labeled per the standing TTS rule"),
    (r"\b(video|site|page|html|ui)\b", "The site/page source in scope",
     "Page or media artifact produced and link-tested"),
    (r"\b(calendar|schedule|cron)\b", "The schedule definition in scope",
     "Schedule active with its next run recorded"),
    (r"\b(test|ci|build|sqa)\b", "The build/test target in scope",
     "Test or CI result recorded with its evidence"),
    (r"\b(credential|password|key|token|security)\b",
     "Credentials stay in the Secure Vault — referenced, never copied into the macro",
     "Access state verified; no credential value recorded"),
    (r"\b(music|score|organ|piano|song)\b", "The music material in scope",
     "Music artifact produced or posted as recorded"),
]

def entities_for(text, slot):
    out = []
    for pat, inp, outp in ENTITIES:
        if re.search(pat, text, re.I):
            out.append(inp if slot == "in" else outp)
        if len(out) >= 3:
            break
    return out

# ------------------------------------------------------------------- safety
CRED_RE = re.compile(r"\b(password|passphrase|token|secret|api[- ]?key)\s*"
                     r"(is|:|=)\s*\S+", re.I)

def safe(sentence):
    if CRED_RE.search(sentence):
        return ("Handle the credential through the Secure Vault "
                "(value never recorded in the macro)")
    return sentence

# --------------------------------------------------------------------- main
def sentences_of(desc):
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+", desc.strip()) if s.strip()]
    return [safe(p.rstrip(".")) for p in parts]

def build_macro(story):
    num = story["number"]
    title = " ".join((story.get("title") or story.get("summary") or "").split())
    desc = " ".join((story.get("description") or "").split())
    kind, p_score, r_score = classify(title, desc)
    text = f"{title}. {desc}"

    imp_name = imperativize(title)
    if kind == "record":
        # Records keep the episode's own words; the prefix marks the kind.
        name = f"Record: {title}"
    elif imp_name != title:
        name = imp_name
    elif title.split(" ")[0].lower().strip(",;:") in BASE_VERBS:
        name = title  # already imperative ('Delete ...', 'Build ...')
    else:
        name = f"Run: {title}"

    sents = sentences_of(desc)
    if kind == "procedure":
        steps = [f"Confirm the scope from the Captain's order: {title}"]
        steps += [imperativize(s, allow_trailing=False) for s in sents[:5]]
        steps.append("Verify the result and report it to the Captain with "
                     "the mechanism (file path, count, ID, or checksum)")
    else:
        steps = [f"Log the episode as it was reported: {title}"]
        steps += [s for s in sents[:5]]
        steps.append("File the record in the Conversations swim lane with "
                     "its source date; take no operational action from it")
    steps = steps[:7]

    if kind == "procedure":
        inputs = ["The Captain's order or approved plan naming the scope"]
        inputs += entities_for(text, "in")
        outputs = entities_for(text, "out")
        if not outputs:
            outputs = ["The change named in the story, in place and verified"]
        outputs.append("Completion report to the Captain with verifiable specifics")
        outputs = outputs[:3]
    else:
        inputs = ["The episode as reported by the Captain"]
        inputs += entities_for(text, "in")[:1]
        outputs = ["A faithful record of the episode in the Conversations lane"]

    resistant = (len(desc) < 100) or (p_score == 0 and r_score == 0)
    return {
        "macro_id": f"MACRO-{num}",
        "from_story": num,
        "name": name,
        "kind": kind,
        "trigger": trigger_for(kind, title, desc),
        "inputs": inputs[:4],
        "steps": steps,
        "outputs": outputs,
        "status": story.get("status"),
        "source_date": story.get("source_date"),
        "swim_lane": "Conversations",
        "is_draft": 1,
    }, resistant

def main():
    stories = json.loads(SRC.read_text(encoding="utf-8"))
    if isinstance(stories, dict):
        stories = stories.get("stories", stories.get("records", []))
    stories = sorted(stories, key=lambda r: r["number"])
    macros, resistant_nums = [], []
    for s in stories:
        m, resistant = build_macro(s)
        macros.append(m)
        if resistant:
            resistant_nums.append(s["number"])
    OUT.write_text(json.dumps(macros, indent=1, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    kinds = Counter(m["kind"] for m in macros)
    statuses = Counter(m["status"] for m in macros)
    trig = Counter(m["trigger"].split(" — ")[0] for m in macros)
    print(f"stories in : {len(stories)}")
    print(f"macros out : {len(macros)} -> {OUT.name}")
    print(f"kinds      : {dict(kinds)}")
    print(f"statuses   : {dict(statuses)}")
    print(f"triggers   : {dict(trig)}")
    print(f"resistant  : {len(resistant_nums)} {resistant_nums[:20]}")
    step_counts = Counter(len(m["steps"]) for m in macros)
    print(f"steps/macro: {dict(sorted(step_counts.items()))}")

if __name__ == "__main__":
    sys.exit(main())
