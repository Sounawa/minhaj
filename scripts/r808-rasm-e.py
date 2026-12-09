#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — poses rasm-wa-dabt-6ep e : 672, 673, 674, 675, 676 (partie 5/6 IA-4)."""
import sys, io, os
sys.path.insert(0, "/home/z/my-project/minhaj-repo/scripts")
os.environ.setdefault("PYTHONUTF8", "1")
from r808_rasm_lib import pose_lessons, part_lessons

DOCS = ["pdf-mut23h3a-672", "pdf-mut23h3a-673", "pdf-mut23h3a-674", "pdf-mut23h3a-675", "pdf-mut23h3a-676"]
pose_lessons("rasm-wa-dabt-6ep", part_lessons(DOCS))
