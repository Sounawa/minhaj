#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — poses rasm-wa-dabt-6ep d : 667, 668, 669, 670, 671 (partie 4/6 IA-4)."""
import sys, io, os
sys.path.insert(0, "/home/z/my-project/minhaj-repo/scripts")
os.environ.setdefault("PYTHONUTF8", "1")
from r808_rasm_lib import pose_lessons, part_lessons

DOCS = ["pdf-mut23h3a-667", "pdf-mut23h3a-668", "pdf-mut23h3a-669", "pdf-mut23h3a-670", "pdf-mut23h3a-671"]
pose_lessons("rasm-wa-dabt-6ep", part_lessons(DOCS))
