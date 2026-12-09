#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — poses rasm-wa-dabt-6ep a : 652, 653, 654, 655, 656 (partie 1/6 IA-4)."""
import sys, io, os
sys.path.insert(0, "/home/z/my-project/minhaj-repo/scripts")
os.environ.setdefault("PYTHONUTF8", "1")
from r808_rasm_lib import pose_lessons, part_lessons

DOCS = ["pdf-mut23h3a-652", "pdf-mut23h3a-653", "pdf-mut23h3a-654", "pdf-mut23h3a-655", "pdf-mut23h3a-656"]
pose_lessons("rasm-wa-dabt-6ep", part_lessons(DOCS))
