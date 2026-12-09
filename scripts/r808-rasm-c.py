#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — poses rasm-wa-dabt-6ep c : 662, 663, 664, 665, 666 (partie 3/6 IA-4)."""
import sys, io, os
sys.path.insert(0, "/home/z/my-project/minhaj-repo/scripts")
os.environ.setdefault("PYTHONUTF8", "1")
from r808_rasm_lib import pose_lessons, part_lessons

DOCS = ["pdf-mut23h3a-662", "pdf-mut23h3a-663", "pdf-mut23h3a-664", "pdf-mut23h3a-665", "pdf-mut23h3a-666"]
pose_lessons("rasm-wa-dabt-6ep", part_lessons(DOCS))
