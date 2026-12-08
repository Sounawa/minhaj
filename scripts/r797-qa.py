#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R797 — QA spécifique leçon 6 taqtit-tanawi-2 (pdf-mut23h30-505).

Sondes structurales et de contenu sur le htmlFr consigné (r797/l06-r797.html).
Sondes « sans balises » : cherchées dans le plain-text (balises retirées),
les autres dans le html brut. Imprime PASS/FAIL par sonde ; exit 1 si échec.
"""
import re, io, sys

PATH = "/home/z/my-project/r797/l06-r797.html"
h = io.open(PATH, encoding="utf-8").read()
plain = re.sub(r"<[^>]+>", "", h)

ok = 0
fail = 0

def html_probe(nom, motif):
    global ok, fail
    bon = motif in h
    ok += bon
    fail += (not bon)
    print(f"  {'PASS' if bon else 'FAIL'}  [html] {nom}")

def plain_probe(nom, motif):
    global ok, fail
    bon = motif in plain
    ok += bon
    fail += (not bon)
    print(f"  {'PASS' if bon else 'FAIL'}  [plain] {nom}")

def count_probe(nom, motif, attendu):
    global ok, fail
    n = plain.count(motif)
    bon = n == attendu
    ok += bon
    fail += (not bon)
    print(f"  {'PASS' if bon else 'FAIL'}  [count] {nom} : {n} (attendu {attendu})")

print("== structure ==")
html_probe("h1 titreFr registre", "<h1>L’ombre (tangente) directe et inversée d’un arc, et sa réciproque</h1>")
html_probe("badge 6/29", '<p class="lesson-badge">Leçon 6 / 29</p>')
n_dt = h.count("<dt>")
bon = n_dt == 3
ok += bon; fail += (not bon)
print(f"  {'PASS' if bon else 'FAIL'}  dt lesson-meta = 3 : {n_dt}")

n_tr = h.count("<tr>")
bon = n_tr == 12 + 3 + 7 + 6 + 8 + 4  # matn + types + ex-a + ex-b + qaws + istithmār
ok += bon; fail += (not bon)
print(f"  {'PASS' if bon else 'FAIL'}  tr total (40) : {n_tr}")

plain_probe("bornes consignées pp. 55-65 dans la meta", "les pages 55 à 65 de l’imprimé")
plain_probe("pré-mappage documenté + première passe + OCR", "la matrice pré-mappée indiquait pp. 55-65")
plain_probe("rubriques finales page 65 documenté", "portées par la seule page 65")

print("== matn ==")
count_probe("12 vers en table", "***", 12)
plain_probe("attribution al-ʿIlmī consignée", "قال العَلامة محمد العَلمي -رحمه الله-")
plain_probe("variance العَلامة/العلائمة consignée", "العلائمة")
plain_probe("motif صَجِيج documenté (sens ṣaḥīḥ)", "الصَّجِيجِ")
plain_probe("fragment وواحد لرتبتين قد أشا", "وواحد لرتبتين قد أشا")
plain_probe("fragment وهكذا ما العدد كان ذا انتشار", "وهكذا ما العدد كان ذا انتشار")
plain_probe("fragment والكسر قط حيث يكون سالبا", "والكسر قط حيث يكون سالبا")
plain_probe("fragment وما كان غير صحيح ركبه", "وما كان غير صحيح ركبه")
plain_probe("fragment ولترفعن آخر ضرب نصب", "ولترفعن آخر ضرب نصب")
plain_probe("العدد cité pour العُدُ", "الْعُدُ")
plain_probe("V12 تمام consigné", "ثَمَامَهْ")
plain_probe("translit V1", "marfūʿu as qāmatun faltaqbismā")
plain_probe("translit V12", "waʾadkhul bithāni khudhuhu aw thamāmah")

print("== charḥ et gloses tranchées ==")
plain_probe("glose بالضرب", "l’élever par la multiplication dans le demi-diamètre")
plain_probe("glose صفره (zéros)", "compléter par les zéros jusqu’à ce qu’on extraie")
plain_probe("glose لوغاريتمية", "logarithmique du premier membre")
plain_probe("istikhlāṣ consigné", "Je détermine la règle d’extraction de l’ombre directe")
plain_probe("qāma des doigts (12)", "des doigts, qui est (12)")
plain_probe("الدفاتق (rang des tables)", "الدَّفَاتِق")
plain_probe("bayānī 3 + 6 = 9 (renversement)", "son complément à dix est neuf")
plain_probe("carré de ṣād 3600", "carré de صَاد (3600)")
plain_probe("وأدخل بثان consigné", "وأدخل بثان خُدْهُ أو ثماامه")
plain_probe("variance ثماامه/ثَمَامَهْ", "variance consignée")

print("== exemples chiffrés ==")
plain_probe("ex-a log12", "1,07918")
plain_probe("ex-a charge", "10,00000")
plain_probe("ex-a rapport tangente", "0,23856")
plain_probe("ex-a antilog", "0,84062")
plain_probe("ex-a quotient", "6928")
plain_probe("ex-a sexagésimal", "55′ 40″ 48‴")
plain_probe("ex-b addition", "1,31774")
plain_probe("ex-b quotient", "2078")
plain_probe("ex-b 20 doigts", "20 doigts 46′ 48″")
plain_probe("qaws numérateur", "3341")
plain_probe("qaws division", "0,9280")
plain_probe("qaws log", "0,84061")
plain_probe("qaws différence", "0,23857")
plain_probe("qaws résultat direct", "60°")
plain_probe("qaws complément", "30°")
plain_probe("réciprocité 144", "144 = 12 × 12")
plain_probe("arrondi 0,23857/0,23856 documenté", "arrondi de table documenté")

print("== rubriques finales p65 ==")
plain_probe("taqwīm 3 items (jargon des astronomes)", "dans le jargon des astronomes")
plain_probe("taqwīm arc 50°", "qaws de 50°")
plain_probe("istithmār 35°", "35°")
plain_probe("istithmār ẓill donné 29 doigts 31′ 48″", "29 doigts 31′ 48″")
plain_probe("istithmār ẓill donné 32 doigts 58′ 12″", "32 doigts 58′ 12″")
plain_probe("cohérence 70° vérifiée", "l’arc de la troisième ligne est soixante-dix degrés")
plain_probe("cases vides laissées à l’élève", "ne donne pas de corrigé")
plain_probe("iʿdād annonce les activités", "activités de valorisation des apprentissages")
print("== figures et sources ==")
plain_probe("2 figures consignées", "figure de l’élévation et de l’ombre par les doigts")
plain_probe("source al-Ḫaṭṭābī p.164", "al-Ḫaṭṭābī, p. 164")
plain_probe("étiquette القايم المنكوس", "القايم المنكوس و هو قطعة")
plain_probe("propriété croisée cotan", "l’ombre directe d’un arc est l’inversée de son complément")
plain_probe("deux tracés consignés", "Les deux tracés consignés structurellement")

print(f"== bilan : {ok} PASS, {fail} FAIL ==")
if fail:
    sys.exit(1)
