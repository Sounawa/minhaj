#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R890 — retouches de longueur (comptage POST-gloses, comme le moteur) + cibles 626.
import json, re, unicodedata
from pathlib import Path

R = Path('/home/z/my-project/minhaj-repo/scripts')


def nfc(s):
    return unicodedata.normalize('NFC', s)


def load(p):
    return json.loads(nfc(Path(p).read_text()))


def save(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf-8')


def w_post(txt):
    """nombre de mots après remplacement des @@clé@@ par une glose (1 mot)."""
    return len(re.sub(r'@@[^@]+@@', ' AR', txt).split())


# --- cibles 626 : troncature avant l'arabe (NFC-stable), verbatim du plain
p = R / 'r890-ent-b.json'
d = load(p)
e = d['pdf-mut23h39-626']['notes']
e[1]['cible'] = 'Vers 136 \u202f: le cœur de la leçon, élidez l’alif dans les trois occurrences de aṣāba'
e[2]['cible'] = 'Vers 137-138 \u202f: le poème énumère ensuite les autres familles du chapitre (ṣād)'
save(p, d)
print('cibles 626 posées')

# --- 639 resume : 77 -> <=75
p = R / 'r890-ent-e.json'
d = load(p)
r = d['pdf-mut23h39-639']['resume']
old = "Dix-septième leçon du manuel de rasm et de ḍabṭ@@ḍabṭ@@"
new = "Dix-septième leçon du livre de rasm et de ḍabṭ@@ḍabṭ@@"
assert old in r
r = r.replace(old, new)
old2 = "puis le jugement de l’alif@@alif@@ terminale au ṭaraf@@ṭaraf@@"
new2 = "puis l’alif@@alif@@ terminale au ṭaraf@@ṭaraf@@"
assert old2 in r
r = r.replace(old2, new2)
d['pdf-mut23h39-639']['resume'] = r
print('639 resume post-gloses :', w_post(r))

# --- 641 resume : 83 -> <=75
r = d['pdf-mut23h39-641']['resume']
old = "Cinq mots du pluriel féminin sain comme maṭwiyāt@@maṭwiyāt@@, l’élision absolue de ar-rīḥ@@ar-rīḥ@@ sauf le premier endroit de la sourate ar-Rūm@@ar-Rūm@@, le pluriel de ʿāʾyit@@ʿāʾyit@@ et ses exceptions dans Yūnus@@Yūnus@@, la yāʾ@@yāʾ@@ d’appel et les alifs@@alifs@@ muʾmal@@muʾmal@@ précédées d’une autre yāʾ@@yāʾ@@."
new = "pluriels féminins sains comme maṭwiyāt@@maṭwiyāt@@, élision absolue de ar-rīḥ@@ar-rīḥ@@ sauf un endroit de ar-Rūm@@ar-Rūm@@, pluriel de ʿāʾyit@@ʿāʾyit@@ et exceptions dans Yūnus@@Yūnus@@, yāʾ@@yāʾ@@ d’appel et alifs@@alifs@@ muʾmal@@muʾmal@@ précédés d’une autre yāʾ@@yāʾ@@."
assert old in r
r = r.replace(old, new)
d['pdf-mut23h39-641']['resume'] = r
print('641 resume post-gloses :', w_post(r))
save(p, d)

# --- notes trop longues -> <=90
FIX = [
 ('r890-ent-f.json', 'pdf-mut23h39-642', 3,
  [("même si la forme s’amende de quelque face du taḥlīf@@taḥlīf@@, en considération de l’origine de la yāʾ@@yāʾ@@ ;",
    "même si la forme s’amende de quelque face du taḥlīf@@taḥlīf@@ ;")]),
 ('r890-ent-f.json', 'pdf-mut23h39-643', 1,
  [("exceptions : ce qui est en deuxième hāʾ@@hāʾ@@ se trace sur la hāʾ@@hāʾ@@,",
    "exceptions : le deuxième hāʾ@@hāʾ@@ se trace sur la hāʾ,"),
   ("l’alif@@alif@@ du tanwīn@@tanwīn@@ est élidée", "l’alif du tanwīn est élidée"),
   ("porte le tanwīn@@tanwīn@@ sur la yāʾ@@yāʾ@@", "porte le tanwīn sur la yāʾ@@yāʾ@@"),
   ("se trace avec nūn@@nūn@@ à tous les exemplaires, pour multiplier le nombre",
    "se trace avec nūn@@nūn@@ partout, pour multiplier le nombre"),
   ("le nom composé du kāf@@kāf@@ de comparaison", "le composé du kāf@@kāf@@ de comparaison"),
   ("sa marque étant la répétition du signe de la lettre", "sa marque étant la répétition du signe"),
   ("le tanwīn@@tanwīn@@ est de l’ordre du ḍabṭ@@ḍabṭ@@", "le tanwīn est de l’ordre du ḍabṭ@@ḍabṭ@@")]),
 ('r890-ent-f.json', 'pdf-mut23h39-643', 2,
  [("la hamza@@hamza@@ de liaison des deux débuts visés se vocalise sur la dernière mīm@@mīm@@, à la version de Warš@@Warš@@ pour le premier, la liaison se mettant au-dessus d’elle au second,",
    "la hamza@@hamza@@ de liaison se vocalise sur la dernière mīm@@mīm@@, version de Warš@@Warš@@ au premier, liaison au-dessus d’elle au second,")]),
 ('r890-ent-f.json', 'pdf-mut23h39-643', 3,
  [("à condition qu’elle se maintienne à la langue dans la liaison et la pause",
    "à condition qu’elle se maintienne à la langue"),
   ("les lettres d’extension élidées sont laissées comme elles sont, à l’image",
    "les lettres d’extension élidées restent telles quelles, à l’image")]),
 ('r890-ent-f.json', 'pdf-mut23h39-645', 2,
  [("en précaution de sa mention d’al-ʾAʿrāf@@al-ʾAʿrāf@@ où la yāʾ@@yāʾ@@ est maintenue pour tous",
    "en précaution de sa mention d’al-ʾAʿrāf@@al-ʾAʿrāf@@ où la yāʾ est maintenue"),
   ("dont le muḥtaraz@@muḥtaraz@@ est vérifié en Yūsuf@@Yūsuf@@",
    "vérifié en Yūsuf@@Yūsuf@@"),
   ("dont le muḥtaraz@@muḥtaraz@@ est la négation selon Warš@@Warš@@",
    "à muḥtaraz@@muḥtaraz@@ négation selon Warš@@Warš@@"),
   ("de la sourate de ʿimrān@@ʿimrān@@", "de ʿimrān@@ʿimrān@@"),
   ("ad-dāʿī@@ad-dāʿī@@ de sourate al-Qamar@@al-Qamar@@", "ad-dāʿī@@ad-dāʿī@@ d’al-Qamar@@al-Qamar@@")]),
]
for f, doc, idx, ops in FIX:
    p = R / f
    d = load(p)
    t = d[doc]['notes'][idx]['note']
    for old, new in ops:
        old, new = nfc(old), nfc(new)
        assert old in t, (doc, idx, old[:50])
        t = t.replace(old, new)
    d[doc]['notes'][idx]['note'] = t
    save(p, d)
    print(f'{doc} note{idx} post-gloses :', w_post(t))
print('retouches terminées')
