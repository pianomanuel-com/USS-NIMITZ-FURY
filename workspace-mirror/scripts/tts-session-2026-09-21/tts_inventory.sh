#!/bin/bash
# TTS upload inventory — lists TTS/Surrender files in ~/workspace/user/files/
# with modification date and size, sorted chronologically.
# Recreated from the 2026-09-21 session.
set -euo pipefail
cd ~/workspace/user/files/
ls -l --time-style=long-iso | grep -iE 'tts|surrender' | awk '{print $6, $7, $8, $5}' | sort
