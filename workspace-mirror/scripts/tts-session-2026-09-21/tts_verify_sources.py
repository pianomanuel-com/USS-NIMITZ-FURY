#!/usr/bin/env python3
"""Verify uploaded .docx sources match the tagged TTS library pieces.

Extracts each source .docx's text and compares its opening against the
corresponding library .txt file, reporting common-prefix length and
whether the library's opening appears in the source.
Recreated from the 2026-09-21 session.
"""
import re
import zipfile

LIB = "/home/hatch/workspace/your_files/tts/stories/"
SRC = "/home/hatch/workspace/user/files/"

PAIRS = [
    ("1._TTS_main.docx", "pinned-1-eve-robert.txt"),
    ("TTS_-1_copy_61_562u.docx", "nylons-alert.txt"),
    ("The_Surrender_Hours_Chapter_One_TTS_54_6y3c.docx",
     "the-surrender-hours-chapter-one.txt"),
]


def docx_text(path):
    z = zipfile.ZipFile(path)
    xml = z.read("word/document.xml").decode("utf-8", "replace")
    text = re.sub(r"<[^>]+>", " ", xml)
    return re.sub(r"\s+", " ", text).strip()


for src_name, lib_name in PAIRS:
    a = docx_text(SRC + src_name)
    b = open(LIB + lib_name).read()
    n = 0
    for x, y in zip(a[:2000], b[:2000]):
        if x == y:
            n += 1
        else:
            break
    print(f"{src_name} -> {lib_name} | common-prefix: {n} chars | "
          f"lib-open-in-src: {b[:300].strip()[:60] in a}")
