#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — réparation du worklog.md : séquences « backslash-n » littérales de l'append
converties en vrais sauts de ligne (défaut d'échappement, consigné)."""
import io

PATH = "/home/z/my-project/minhaj/worklog.md"
c = io.open(PATH, encoding="utf-8").read()

before = c.count("\\n")
c = c.replace("trace 4911178e72392b5ec6d65a3a7104f94b\n\\n\\n## R812",
              "trace 4911178e72392b5ec6d65a3a7104f94b\n\n## R812")
c = c.replace("trace 093609e7d96a661099c11ba120f2663e\\n",
              "trace 093609e7d96a661099c11ba120f2663e\n")
# filet de sécurité : aucune séquence littérale dans la zone R812 (les 7 restantes
# sont un artefact préexistant d'une ronde ancienne — ligne ~18152, hors périmètre)
zone = c[c.find("## R812"):]
assert "\\n" not in zone, f"encore {zone.count(chr(92)+'n')} séquence(s) littérale(s) dans R812"
io.open(PATH, "w", encoding="utf-8").write(c)
print(f"worklog réparé : {before} séquence(s) littérale(s) avant, 0 après ; longueur {len(c)}")
