#!/usr/bin/env python3
"""Build the comps database: market comparables for Robert's app portfolio.

Idempotent: safe to re-run. Builds to a temp file and atomically replaces
comps.sqlite3 so a failed run never leaves a half-written database.
(c) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
"""
import os
import sqlite3
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_PATH = os.path.join(HERE, "schema.sql")
DB_PATH = os.path.join(HERE, "comps.sqlite3")

VD = "2026-09-18"

# (name, maker, platforms, category, pricing_model, key_features,
#  similar_to, differentiation, source_url, verified_date, confidence)
COMPS = [
    (
        "Pantio",
        "",
        "Web",
        "memory-timeline",
        "",
        "Guided life-story prompts organized by life chapter (childhood, "
        "relationships, career, beliefs, legacy); built for an adult child "
        "guiding an aging parent; interface designed for non-technical users; "
        "output is a complete, shareable, chronological memory book.",
        "Amble",
        "Amble is a private walkable timeline the traveler walks himself, one "
        "memory at a time, in his own words - not a guided Q&A producing a "
        "book; built child-simple for cognitive decline with a single Pause "
        "control.",
        "http://news.connecticutchronicle.com/story/603181/best-apps-to-preserve-a-parents-life-story-in-2026-pantio.html",
        VD, "reported",
    ),
    (
        "StoryWorth",
        "",
        "Email / web; printed book",
        "memory-timeline",
        "Paid subscription (details unverified)",
        "One emailed prompt per week; answers collected over a year into a "
        "printed book; founded 2012, headquartered in San Francisco; described "
        "as the most widely adopted paid life-story subscription in the US.",
        "Amble",
        "An email-prompt-to-book pipeline; Amble is an incremental living "
        "archive walked in the app, not a yearly print product.",
        "http://news.connecticutchronicle.com/story/603181/best-apps-to-preserve-a-parents-life-story-in-2026-pantio.html",
        VD, "reported",
    ),
    (
        "Remento",
        "",
        "Mobile app",
        "memory-timeline",
        "",
        "Voice-recorded stories with automatic transcription; audio-first "
        "workflow for people who prefer speaking to typing; preserves the "
        "speaker's actual voice; founded 2021.",
        "Amble",
        "Audio-first story capture; Amble preserves the traveler's own words "
        "as walkable memories, paced one at a time, private by design.",
        "http://news.connecticutchronicle.com/story/603181/best-apps-to-preserve-a-parents-life-story-in-2026-pantio.html",
        VD, "reported",
    ),
    (
        "Keepsake Family History",
        "Sarah & Sam Savelli",
        "Mobile app",
        "memory-timeline",
        "",
        "Turns photographs, letters, recordings and recipes into biographies; "
        "story engine transcribes voices and handwriting into editable "
        "chapters; guided prompts; timelines and family trees included.",
        "Amble",
        "An ancestor-biography builder from family materials; Amble is the "
        "traveler's own first-person road, walked again - one memory at a time.",
        "https://thebathandwiltshireparent.co.uk/2026/07/wiltshire-family-history-app-helps-turn-memories-into-lasting-life-stories/",
        VD, "reported",
    ),
    (
        "GreyMatters",
        "Jennifer Rozbruch",
        "iPad (iOS)",
        "dementia-reminiscence",
        "Free (reported)",
        "Storybook-format timelines of music, photos and stories from a "
        "person's life; pre-loaded era pop-culture content (music, film "
        "clips); includes games; Fast Company 2018 World Changing Ideas "
        "apps-category winner.",
        "Amble",
        "A caregiver-assembled reminiscence storybook. Only maker/press claims "
        "recorded here - no efficacy claim. Amble is the traveler's own "
        "archive in his own words, designed to be walked as cognition changes.",
        "https://www.fastcompany.com/40554084/2018-world-changing-ideas-awards-winners-apps-greymatters",
        VD, "reported",
    ),
    (
        "Recollect - Dementia Care",
        "Mythos Foundation (per Play Store listing)",
        "Android (Play Store)",
        "dementia-reminiscence",
        "",
        "All-in-one dementia home-care app: Memories page (image, title, "
        "description, location, audio immersion), Memory Carousel, relatives "
        "with photos, medication tracking, mood markers, calendar.",
        "Amble",
        "A dementia home-care management suite for families and caregivers; "
        "Amble is not a care-management tool - it is the traveler's own "
        "memory road.",
        "https://play.google.com/store/apps/details?id=com.mythosfoundation.recollect&hl=en_US",
        VD, "reported",
    ),
    (
        "RE:Collection",
        "Maxis",
        "iOS / Android",
        "dementia-reminiscence",
        "",
        "Data-driven reminiscence app; customizable photo/video 'moments'; AR "
        "camera plays memory videos when pointed at physical photos; "
        "caregiver analytics on which memory triggers matter most.",
        "Amble",
        "A telco-built reminiscence product with AR and caregiver analytics; "
        "Amble keeps the traveler's data under his own keys, private, walked "
        "one memory at a time.",
        "https://soyacincau.com/2020/01/16/maxis-new-app-tech-help-dementia-patients-recollection-unforgettable/amp/",
        VD, "reported",
    ),
    (
        "Kodak Memory Shots",
        "Kodak (with agency Happiness)",
        "Web",
        "dementia-reminiscence",
        "",
        "AI-generated photos from typed memory descriptions, styled to match "
        "the Kodak camera of the era; conversation starter for caregivers; "
        "developed with dementia researchers and professors.",
        "Amble",
        "Generates synthetic images for memories with no photo; Amble works "
        "only from the traveler's real materials and own words - nothing "
        "fabricated.",
        "https://www.mcknights.com/news/kodak-launches-reminiscence-therapy-tool-for-people-with-dementia/",
        VD, "reported",
    ),
    (
        "Living Memory Home for Dementia Care Pairs",
        "USC Leonard Davis School of Gerontology (research)",
        "Web",
        "dementia-reminiscence",
        "Research pilot (not a consumer product)",
        "Web-based reminiscence 'rooms' with photos and writing activities "
        "for patient-caregiver pairs; small pilot trial reported in JAMA "
        "Network Open.",
        "Amble",
        "A research tool for care pairs; Amble is a personal product, not a "
        "study instrument - researcher claims recorded, no efficacy claim "
        "made here.",
        "https://www.drugs.com/news/website-helps-dementia-patients-caregivers-bond-reminisce-129763.html",
        VD, "reported",
    ),
    (
        "Obsidian",
        "",
        "Windows, macOS, Linux, iOS, iPadOS, Android",
        "personal-console",
        "Free for individuals; Sync $4/mo",
        "Local-first Markdown notes; second-brain knowledge management; "
        "optional paid sync.",
        "private-console",
        "A note-centric second brain; Robert's console is a whole-life mirror "
        "- calendar, inbox, contacts, photos, health, notes, treasury - "
        "encrypted, keys on the big-three clouds only.",
        "https://www.xda-developers.com/used-obsidian-months-this-thing-made-idea-second-brain-finally-click/",
        VD, "reported",
    ),
    (
        "AFFiNE",
        "",
        "",
        "personal-console",
        "Free / open source (reported)",
        "Open-source knowledge management; journal-first daily pages; edgeless "
        "whiteboard canvas; tags and collections; described as private and "
        "fast.",
        "private-console",
        "A docs-and-whiteboard workspace; the console is an operator's "
        "command center for a life, not a docs app.",
        "https://www.xda-developers.com/tried-every-knowledge-management-app-one-that-stuck-wasnt-obsidian-notion/",
        VD, "reported",
    ),
    (
        "SecondBrain (Piero Sierra)",
        "Piero Sierra (open source)",
        "macOS (app)",
        "personal-console",
        "Free / open source",
        "Folder-based knowledge base; auto-organized cross-linked wiki; "
        "natural-language Q&A with sources; local dashboard app.",
        "private-console",
        "An AI-organized folder wiki; the console is Robert's dev-lifecycle "
        "operator surface (ManuelOps) plus life mirror - automation, SQA "
        "trails, release books.",
        "https://github.com/PieroSierra/SecondBrain",
        VD, "reported",
    ),
    (
        "Cloud Gardens",
        "",
        "Windows / macOS (Steam)",
        "contemplative-3d",
        "$17.99 (Steam)",
        "Plant seeds to overgrow lo-fi urban-decay dioramas; sandbox mode "
        "with no goals; multi-chapter campaign; generative soundscapes by "
        "Amos Roddy.",
        "public-front",
        "A commercial chill game with puzzles and a campaign; Tree Dimension "
        "World is a contemplative public front, not a game to win - and "
        "nothing in the cosmology is for sale.",
        "https://store.steampowered.com/app/1372320/Cloud_Gardens/?snr=1_1056_4_1056_1057&curator_clanid=25772060",
        VD, "verified",
    ),
    (
        "Arboreal",
        "",
        "Windows (Steam)",
        "contemplative-3d",
        "",
        "Grow a fruit tree from seed (36 species, grafting); nature spirits; "
        "three modes including a Zen Garden.",
        "public-front",
        "A tree-growing game with goals and automation; the public front is a "
        "still, walkable world - one traveler, one tree, no win state.",
        "https://store.steampowered.com/app/1493570/Arboreal/",
        VD, "verified",
    ),
    (
        "Winds & Leaves",
        "Trebuchet",
        "PlayStation VR",
        "contemplative-3d",
        "",
        "Peaceful VR tree-planting; reforest a barren world; a 4-5 hour "
        "experience with minimal challenge.",
        "public-front",
        "A VR game about reforesting; the public front is a quiet static web "
        "world anyone can visit - no headset, no objectives.",
        "https://www.uploadvr.com/winds-and-leaves-review/",
        VD, "reported",
    ),
]

META = {
    "release_status": "pre-release",
    "release_version": "1.0-pre",
    "release_date": "2026-09-18",
    "owner": "Joseph Robert Manuel, IV",
    "content_framing": (
        "Market comparables only. Senior/dementia entries record maker and "
        "press claims; no medical or efficacy claims are made here. The "
        "Monopoly cosmology is excluded from comps (standing rule: never "
        "for sale)."
    ),
}


def build():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = f.read()
    fd, tmp = tempfile.mkstemp(suffix=".sqlite3", dir=HERE)
    os.close(fd)
    try:
        conn = sqlite3.connect(tmp)
        try:
            conn.executescript(schema)
            conn.executemany(
                """INSERT INTO comps
                   (name, maker, platforms, category, pricing_model,
                    key_features, similar_to, differentiation,
                    source_url, verified_date, confidence)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?)
                   ON CONFLICT(name) DO UPDATE SET
                     maker=excluded.maker, platforms=excluded.platforms,
                     category=excluded.category,
                     pricing_model=excluded.pricing_model,
                     key_features=excluded.key_features,
                     similar_to=excluded.similar_to,
                     differentiation=excluded.differentiation,
                     source_url=excluded.source_url,
                     verified_date=excluded.verified_date,
                     confidence=excluded.confidence""",
                COMPS,
            )
            conn.executemany(
                "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                list(META.items()),
            )
            conn.commit()
            (ok,) = conn.execute("PRAGMA integrity_check").fetchone()
            assert ok == "ok", ok
            (n,) = conn.execute("SELECT COUNT(*) FROM comps").fetchone()
            assert n == len(COMPS), (n, len(COMPS))
        finally:
            conn.close()
        os.replace(tmp, DB_PATH)
        print(f"built {DB_PATH}: {len(COMPS)} comps, integrity ok")
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


if __name__ == "__main__":
    build()
