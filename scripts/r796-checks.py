#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R796 — vérification arithmétique des exemples de la leçon 5 (pp.46-54)."""
import math

def check(name, cond):
    print(("OK   " if cond else "ECHEC"), name)

# Exemple 1 : jayb mabsūṭ de 20°
check("ratio table sin20° = 9,53405",
      round(math.log10(math.sin(math.radians(20)) * 10**10), 5) == 9.53405)
check("3420 x 6 = 20520", 3420 * 6 == 20520)
check("520 x 6 = 3120", 520 * 6 == 3120)
check("20 x 6 = 120", 20 * 6 == 120)
# 0,3420 x 60 = 20,52 -> 20° 31' 12"
dec = 0.3420 * 60
check("0,3420 x 60 = 20,52", round(dec, 4) == 20.52)
check("reste 0,52 x 60 = 31,2 -> 31' 12''", round((dec - 20) * 60, 2) == 31.2)
# algorithme du livre : 3420x6=20520 -> "20" degres ; reste 520 ; 520x6=3120 -> "31" minutes ; reste 20 ; 20x6=120 -> "12" secondes
check("algorithme livre 20°31'12''", (20520 // 1000 == 20) and (3120 // 100 == 31) and (120 // 10 == 12))

# Exemple 2 : qaws du jayb mabsūṭ 20°31'12''
bisṭ = 20 * 3600 + 31 * 60 + 12
check("bisṭ 20x3600+31x60+12 = 73872", bisṭ == 73872)
check("(20x60+31)x60+12 = 73872", (20 * 60 + 31) * 60 + 12 == 73872)
check("20x60 = 1200 ; 1200+31 = 1231 ; 1231x60 = 73860 ; 73860+12 = 73872",
      20 * 60 == 1200 and 1200 + 31 == 1231 and 1231 * 60 == 73860 and 73860 + 12 == 73872)
check("73872 / 216000 = 0,342", round(73872 / 216000, 6) == 0.342)
# division posée imprimée : 738720-648000=090720 ; x10=907200-864000=043200 ; x10=432000-432000=0 ; quotient 3420
q, r = divmod(738720, 216000)
check("738720 = 216000 x 3 + 90720", q == 3 and r == 90720)
check("907200 = 216000 x 4 + 43200", divmod(907200, 216000) == (4, 43200))
check("432000 = 216000 x 2 + 0", divmod(432000, 216000) == (2, 0))
check("quotient 3420, reste 0", round(738720 / 216000, 5) == 3.42)
# ratio du 3420 (nombre entier, part 1)
check("ratio log10(3420) = 3,53403", round(math.log10(3420), 5) == 3.53403)
check("3,53403 + 6 = 9,53403", round(3.53403 + 6, 5) == 9.53403)
check("ratio sin20 calcule 9,53403 ~ imprime 9,53403 (0,342 tronque)",
      round(math.log10(0.342) + 10, 5) == 9.53403)
# arc retrouve ~ 20 degres
check("10^(9,53403-10) -> sin a = 0,3420 -> a ~ 20°",
      round(math.degrees(math.asin(10 ** (9.53403 - 10))), 2) == 20.00)

# Méthode du livre appliquée à 28° (taqwîm, item 2) : sin 28 ~ 0,4695
v = round(math.sin(math.radians(28)), 4) * 10000   # 4695
d, m, s = v * 6, (v * 6 % 1000), None
deg = v * 6 // 1000            # 28
rest = v * 6 % 1000            # 170
mnt = rest * 6 // 100          # 10
rest2 = rest * 6 % 100         # 20
sec = rest2 * 6 // 10          # 12
check("28°: 4695x6=28170 -> 28° ; 170x6=1020 -> 10' ; 20x6=120 -> 12''",
      (v, deg, rest, mnt, rest2, sec) == (4695, 28, 170, 10, 20, 12))
check("sin28 tronque 0,4695 x 60 = 28,17 -> 28° 10' 12''",
      round(0.4695 * 60, 2) == 28.17)

# taqwîm item 3 : bisṭ du jayb 5°40'53''
b2 = 5 * 3600 + 40 * 60 + 53
check("bisṭ 5°40'53'' = 20453 ; /216000 = 0,09469",
      b2 == 20453 and round(b2 / 216000, 5) == 0.09469)

# complément : sin 20 = cos 70
check("sin 20° = cos 70°", abs(math.sin(math.radians(20)) - math.cos(math.radians(70))) < 1e-12)
print("fin des vérifications")
