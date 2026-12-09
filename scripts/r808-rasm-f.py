#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — poses rasm-wa-dabt-6ep f : 677, 678, 679, 680 (partie 6/6 IA-4)."""
import sys, io, os
sys.path.insert(0, "/home/z/my-project/minhaj-repo/scripts")
os.environ.setdefault("PYTHONUTF8", "1")
from r808_rasm_lib import pose_lessons, part_lessons

DOCS = ["pdf-mut23h3a-677", "pdf-mut23h3a-678", "pdf-mut23h3a-679", "pdf-mut23h3a-680"]
pose_lessons("rasm-wa-dabt-6ep", part_lessons(DOCS))
