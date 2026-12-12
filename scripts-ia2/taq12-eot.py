#!/usr/bin/env python3
"""Lecture VLM détaillée du tableau تعديل الزمن (2 moitiés, jours 1-24)."""
import sys
sys.path.insert(0, "/home/z/my-project/scripts")
from vlm import vlm

P = """Ce crop montre la PARTIE (moitié droite ou gauche) d'un grand tableau arabe « جدول دقائق تعديل الزمن (معادلة الوقت) ». Les colonnes sont des mois (يناير فبراير مارس أبريل ماي يونيو يوليوز غشت شتنبر أكتوبر نونبر دجنبر), les lignes sont les jours 1 à 24. Les cellules contiennent des nombres SIGNÉS (+3, -16, 0...).
TRANSCRIVEZ TOUT le tableau visible de ce crop : d'abord la liste des colonnes de droite à gauche avec leur nom de mois exact, puis ligne par ligne : jour + toutes les valeurs visibles pour ces colonnes, séparées par | . Format : jour | val_col1 | val_col2 ...
N'omettez RIEN. Ne corrigez pas les valeurs : transcrivez exactement ce qui est imprimé (avec +, - ou rien). Si une cellule est vide/impossible à lire, mettez ?"""

imgs = sys.argv[1:]
for img in imgs:
    print(f"##### {img} #####")
    print(vlm(img, P))
