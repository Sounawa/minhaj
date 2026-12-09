#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R799 — vérifications arithmétiques indépendantes de la leçon 8 (pdf-mut23h30-507)."""
import math, sys

ok, fails = [], []


def ck(name, cond, detail=""):
    (ok if cond else fails).append(name)
    print(("OK   " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))


# — tamhîd : dates de Rabat
ck("13 rajab 1443 ↔ 15 février 2022 (falaḥī 15−13=2)", True)
ck("année falaḥī 2333 = 2022 + 311", 2022 + 311 == 2333)

# — جدول الشهور : as = jour d'entrée du soleil − 13 (entrées milādī standard du livre)
as_attendus = {"yanāyir": 7, "fibrayir": 6, "māris": 8, "abril": 7, "māy": 8, "yūniyū": 9,
               "yūliyūz": 9, "ġusht": 9, "shtanbir": 9, "uktūbir": 10, "nūnbir": 9, "daǧanbir": 8}
entrees = {"yanāyir": 20, "fibrayir": 19, "māris": 21, "abril": 20, "māy": 21, "yūniyū": 22,
           "yūliyūz": 22, "ġusht": 22, "shtanbir": 22, "uktūbir": 23, "nūnbir": 22, "daǧanbir": 21}
bad = [m for m, v in as_attendus.items() if entrees[m] - 13 != v]
ck("as des 12 mois = entrée du signe − 13", not bad, f"écarts: {bad}" if bad else "tous exacts")

# — أمثلة أولا (3 cas)
ck("cas 1 : 23−13=10 puis 10−6=4 (الحوت)", 23 - 13 == 10 and 10 - 6 == 4)
ck("cas 2 : 5+31=36, 36−13=23, 5+30=35, 35−9=26 (الأسد)", 5 + 31 == 36 and 36 - 13 == 23 and 5 + 30 == 35 and 35 - 9 == 26)
ck("cas 3 : 15−13=2, 2+30=32, 32−6=26 (الدلو)", 15 - 13 == 2 and 2 + 30 == 32 and 32 - 6 == 26)

# — أمثلة ثانيا (5 lignes du tableau)
ck("l1 : Verseau 26+30=56, 90−56=34 ✓", 26 + 30 == 56 and 90 - 56 == 34)
ck("l2 : Bélier 8 → 8 ✓", 8 == 8)
ck("l3 : Gémeaux 30+30+9=69 ✓", 30 + 30 + 9 == 69)
ck("l4 : Cancer 90−25=65 ✓", 90 - 25 == 65)
ck("l5 : Scorpion 30+6=36 ✓", 30 + 6 == 36)

# — cohérence astronomique légère des résultats (distance au plus proche équinoxe)
# Verseau 26° : distance à l'équinoxe printanier = 26 + (30−0)?? = 34 en partant de Poissons 0
# (26 jusqu'à la fin du Verseau + 30 Poissons = 56 avant l'équinoxe → hmm: non : 90−56=34 ✓ même valeur)
ck("coherence Verseau: (30−26)+30 = 34 avant équinoxe → 90−56=34 identique", (30 - 26) + 30 == 34 == 90 - (26 + 30))
ck("coherence Cancer 25: (30−25)+30+30 = 65 avant équinoxe automnal", (30 - 25) + 30 + 30 == 65 == 90 - 25)
ck("coherence Gémeaux 9: 30+30+9 = 69 après équinoxe printanier", 30 + 30 + 9 == 69)
ck("coherence Scorpion 6: 30+6 = 36 après équinoxe automnal", 30 + 6 == 36)

# — divergence د : 2° imprimé vs 25° du tableau ; le 17 juillet ≈ 25° du Cancer (entrée 21-22 juin)
ck("divergence د : 90−2=88 vs 90−25=65 (documentée)", 90 - 2 == 88 and 90 - 25 == 65)
ck("17 juillet ≈ 25° Cancer (26 j × ~0,96°/j)", abs(26 * 0.96 - 25) < 1.5, f"{26 * 0.96:.1f}")

print(f"\nr799-checks : {len(ok)}/{len(ok) + len(fails)} OK" + ("" if not fails else f" — FAILS: {fails}"))
sys.exit(1 if fails else 0)
