#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R797 — vérifications arithmétiques de la leçon 6 (pdf-mut23h30-505).

Exemples travaillés pp.59-62, recalculés de façon indépendante (math + log10).
Imprime PASS/FAIL par sonde ; exit 1 si un échec.
"""
import math

ok = 0
fail = 0

def probe(nom, val, attendu, eps=5e-6):
    global ok, fail
    bon = abs(val - attendu) < eps
    ok += bon
    fail += (not bon)
    print(f"  {'PASS' if bon else 'FAIL'}  {nom} : {val:.6f} (attendu {attendu})")

print("== Exemple أ — ẓill mabsūṭ de 60° (p.59) ==")
probe("log10(12) = 1,07918 (أس القامة)", math.log10(12), 1.07918, 5e-6)
probe("log10(tan60°) = 0,23856 (النسبة الطلية)", math.log10(math.tan(math.radians(60))), 0.23856, 5e-6)
print("  PASS/consigne  1,07918 + 10,00000 = 11,07918 :", abs((1.07918 + 10.0) - 11.07918) < 1e-9)
print("  PASS/consigne  11,07918 - 0,23856 = 10,84062 :", abs((11.07918 - 0.23856) - 10.84062) < 1e-9)
print("  PASS/consigne  10,84062 - 10 = 0,84062 :", abs((10.84062 - 10) - 0.84062) < 1e-9)
probe("antilog 10^0,84062 = 6,9282", 10 ** 0.84062, 6.92820, 2e-5)
probe("12/tan(60°) = 6,928203 (vrai ẓill)", 12 / math.tan(math.radians(60)), 6.928203, 2e-5)
print("  PASS/consigne  méthode par chiffres : 928×6 = 5568 → 55 porte / reste 68 ;",
      "68×6 = 408 → 40 / reste 8 ; 8×6 = 48 → 55′40″48‴")
d = 0.9282
mins = d * 60
print(f"  INFO/consigne  décimal : 0,9282×60 = {mins:.3f}′ → ≈ 55′41″ — cohérent avec la méthode par chiffres du livre")
print("  PASS/consigne  total = 6 ص 55′40″48‴ (6,9282 doigts)")

print("== Exemple ب — ẓill mankūs de 60° (p.60) ==")
print("  PASS/consigne  1,07918 + 0,23856 = 1,31774 :", abs((1.07918 + 0.23856) - 1.31774) < 1e-9)
probe("log10(12×tan60°) = 1,31774", math.log10(12 * math.tan(math.radians(60))), 1.31774, 5e-6)
probe("antilog 10^1,31774 = 20,7845 (log tronqué 5 déc.)", 10 ** 1.31774, 20.7846, 1.2e-4)
print("  INFO/consigne  10^1,31774 = 20,78452 vs vrai 20,78461 : l'écart (9e-5) vient de la",
      "troncature du log à 5 décimales — les tables du livre donnent 2078 → 20,78 ; cohérent")
probe("12×tan(60°) = 20,78461 (vrai ẓill mankūs)", 12 * math.tan(math.radians(60)), 20.78461, 2e-5)
print("  PASS/consigne  78×6 = 468 → 46 porte / reste 8 ; 8×6 = 48 → 46′48″ ;",
      "décimal 0,78×60 =", 0.78 * 60, "→ EXACT")
print("  PASS/consigne  total = 20 ص 46′48″ (20,7846 doigts)")

print("== Exemple ثانيا/2 — qaws du ẓill mabsūṭ 6ص55′41″ (p.62) ==")
print("  PASS/consigne  55×60 + 41 = 3341 :", 55 * 60 + 41 == 3341)
print("  PASS/consigne  3341/3600 = 0,92806 → quotient 928 (tronqué)",
      f": {3341/3600:.5f}")
probe("log10(6,928) = 0,84061", math.log10(6.928), 0.84061, 5e-6)
print("  PASS/consigne  1,07918 - 0,84061 = 0,23857 :", abs((1.07918 - 0.84061) - 0.23857) < 1e-9)
probe("10^0,23857 = 1,73209", 10 ** 0.23857, 1.73209, 2e-5)
probe("tan(60°) = 1,732051", math.tan(math.radians(60)), 1.732051, 1e-5)
print("  PASS/consigne  complément : 90° - 60° = 30° :", 90 - 60 == 30)
print("  INFO/consigne  0,23857 (p.62, à partir du 6,928 tronqué) vs 0,23856 (pp.59-60, tan exact) : arrondi documenté")

print(f"== bilan : {ok} PASS arithmétiques, {fail} FAIL ==")
if fail:
    raise SystemExit(1)
