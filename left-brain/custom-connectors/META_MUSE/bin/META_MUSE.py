#!/usr/bin/env python3
"""Command wrapper for the META_MUSE module."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import META_MUSE  # noqa: E402


if __name__ == "__main__":
    sys.exit(META_MUSE.main())
