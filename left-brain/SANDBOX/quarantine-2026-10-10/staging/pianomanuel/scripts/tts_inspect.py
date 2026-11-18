#!/usr/bin/env python3
"""TTS file inspector — recreated from the 2026-09-21 session.

Usage:
  tts_inspect.py marker <file> <pattern>
      Count case-insensitive regex matches of <pattern> in <file>
      (plain text or .docx). Used to verify exclusion markers.
  tts_inspect.py docxtext <file.docx> [chars]
      Extract and print the head of a .docx's text.
  tts_inspect.py corrupt <file>
      Probe whether a file's bytes flate-decompress (PDF text dumps).
"""
import re
import sys
import zlib
import zipfile


def read_text(path):
    if path.lower().endswith(".docx"):
        z = zipfile.ZipFile(path)
        xml = z.read("word/document.xml").decode("utf-8", "replace")
        text = re.sub(r"<[^>]+>", " ", xml)
        return re.sub(r"\s+", " ", text).strip()
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def cmd_marker(path, pattern):
    text = read_text(path)
    n = len(re.findall(pattern, text, re.I))
    print(f"{pattern!r} matches in {path}: {n}")


def cmd_docxtext(path, chars=800):
    text = read_text(path)
    print(f"{len(text)} chars")
    print(text[:int(chars)])


def cmd_corrupt(path):
    data = open(path, "rb").read()
    try:
        zlib.decompress(data[:200000])
        print(f"{path}: decompresses OK")
    except Exception as e:
        print(f"{path}: CORRUPT ({e})")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, path = sys.argv[1], sys.argv[2]
    if cmd == "marker":
        cmd_marker(path, sys.argv[3])
    elif cmd == "docxtext":
        cmd_docxtext(path, sys.argv[3] if len(sys.argv) > 3 else 800)
    elif cmd == "corrupt":
        cmd_corrupt(path)
    else:
        sys.exit(f"unknown command: {cmd}")
