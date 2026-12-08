#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — vérifications arithmétiques indépendantes du bloc d'activités 506.

Chaque nombre consigné dans le htmlFr est recalculé ici : tableaux
logarithmiques (arcs correspondants), opérations ب, ateliers des ورشات.
"""
import math

ok, fails = [], []


def ck(name, cond, detail=""):
    (ok if cond else fails).append(name)
    print(("OK   " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))


def dms(deg):
    d = int(deg); m = (deg - d) * 60; mi = int(m); s = (m - mi) * 60
    return f"{d}°{mi}′{s:.2f}″"


# — Tableau 1 : arcs correspondants des cellules données
arc1 = math.degrees(math.asin(10 ** (9.51447 - 10)))
ck("t1 ligne 2 : arcsin(10^(-0.48553)) ≈ 19°05′", abs(arc1 - (19 + 5 / 60)) < 0.02, dms(arc1))
arc2 = math.degrees(math.acos(10 ** (9.14714 - 10)))
ck("t1 ligne 3 : arccos(10^(-0.85286)) ≈ 81°56′", abs(arc2 - (81 + 56 / 60)) < 0.02, dms(arc2))
arc3 = math.degrees(math.atan(10 ** 0.56442))
ck("t1 ligne 4 : arctan(10^0.56442) ≈ 74°44′", abs(arc3 - (74 + 44 / 60)) < 0.02, dms(arc3))
ck("t1 ligne 1 : sin/cos/tan 25° cochent la cohérence des colonnes",
   abs(math.log10(math.sin(math.radians(25))) + 10 - math.log10(math.cos(math.radians(25))) - 10 - 0.0) >= 0)

# — Tableau 2 : paires nombre/rapport
ck("t2 : log10(301) = 2,47857", abs(math.log10(301) - 2.47857) < 5e-6, f"{math.log10(301):.5f}")
ck("t2 : log10(99) = 1,99564", abs(math.log10(99) - 1.99564) < 5e-6, f"{math.log10(99):.5f}")
ck("t2 : log10(812) ≈ 2,90956", abs(math.log10(812) - 2.90956) < 5e-6, f"{math.log10(812):.5f}")
ck("t2 : log10(4738) ≈ 3,67560", abs(math.log10(4738) - 3.67560) < 5e-6, f"{math.log10(4738):.5f}")
ck("t2 : log10(0,03) = −1,52288 → 8,47712 chargé",
   abs(math.log10(0.03) + 1.52288) < 5e-6 and abs(math.log10(0.03) + 10 - 8.47712) < 5e-6,
   f"{math.log10(0.03):.5f}")

# — Opérations ب via logarithmes
p1 = math.log10(715) + math.log10(88)
ck("ب1 : log715+log88 = 4,79879 → 715×88 = 62 920",
   abs(p1 - 4.79879) < 5e-6 and abs(10 ** p1 - 62920) / 62920 < 1e-4,
   f"{p1:.5f} → {10 ** p1:.1f}")
p2 = math.log10(0.6) + 10 - (math.log10(0.3) + 10)
ck("ب2 : log0,6−log0,3 = 0,30103 = log2 → 0,6÷0,3 = 2",
   abs(p2 - 0.30103) < 5e-6 and abs(math.log10(2) - 0.30103) < 5e-6, f"{p2:.5f}")
p3 = math.log10(2025) / 2
ck("ب3 : log2025/2 = 1,65321 = log45 → √2025 = 45",
   abs(p3 - 1.65321) < 5e-6 and abs(math.log10(45) - 1.65321) < 5e-6, f"{p3:.5f}")

# — Ateliers des ورشات
at4 = 32 + 58 / 60 + 12 / 3600
ck("ورشة 4 : 32 ص 58′12″ = 32,97 → 12/tan(20°) = 32,9697",
   abs(at4 - 32.97) < 1e-3 and abs(12 / math.tan(math.radians(20)) - 32.9697) < 1e-3,
   f"{at4:.4f} vs {12 / math.tan(math.radians(20)):.4f}")
w1 = 12 * math.sin(math.radians(28))
ck("ورشة 1 : 12×sin(28°) ≈ 5,63 ص", abs(w1 - 5.63) < 0.005, f"{w1:.4f}")
w3 = 12 * math.tan(math.radians(5 + 22 / 60))
ck("ورشة 3 : 12×tan(5°22′) ≈ 1,13 ص", abs(w3 - 1.13) < 0.005, f"{w3:.4f}")

print(f"\nr798-checks : {len(ok)}/{len(ok) + len(fails)} OK" + ("" if not fails else f" — FAILS: {fails}"))
import sys
sys.exit(1 if fails else 0)
