#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — poses rasm-wa-dabt-6ep b : 657, 658, 659, 660, 661 (partie 2/6 IA-4)."""
import sys, io, os
sys.path.insert(0, "/home/z/my-project/minhaj-repo/scripts")
os.environ.setdefault("PYTHONUTF8", "1")
from r808_rasm_lib import pose_lessons, part_lessons

DOCS = ["pdf-mut23h3a-657", "pdf-mut23h3a-658", "pdf-mut23h3a-659", "pdf-mut23h3a-660", "pdf-mut23h3a-661"]
pose_lessons("rasm-wa-dabt-6ep", part_lessons(DOCS))
