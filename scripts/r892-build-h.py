#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R892 lot H — assemble r892-ent-h.json (16805 notices biographiques, 16806 sources et références)
# Cibles extraites verbatim des plain ; comptes de mots post-gloses vérifiés avant écriture.
import json, re, unicodedata
from pathlib import Path

WORK = Path('/home/z/my-project/work/r892')
OUT = Path('/home/z/my-project/minhaj-repo/scripts/r892-ent-h.json')
LEX = json.load(open(WORK / 'lexique-aggregat.json', encoding='utf-8'))

def lines(doc):
    return [l for l in (WORK / 'plain' / f'{doc}.txt').read_text('utf-8').splitlines()
            if l.strip() and not l.startswith('###')]

def frag(doc, pattern):
    hits = []
    for l in lines(doc):
        m = re.search(pattern, l)
        if m:
            hits.append(m.group(0))
    assert len(hits) == 1, (doc, pattern, len(hits))
    f = hits[0]
    assert unicodedata.is_normalized('NFC', f), ('NFD ?', f)
    wc = len(f.split())
    assert 8 <= wc <= 25, ('CIBLE LONG', doc, wc, f)
    return f

def wc(t):
    return len(re.sub(r'@@[^@]+@@', ' اا', t).split())

def check(s):
    assert "'" not in s, s
    assert '—' not in s and '–' not in s, s
    assert not re.search(r'[ \t]{2,}', s), s
    assert '<' not in s and '>' not in s, s
    assert s.count('«') == s.count('»'), s
    assert not re.search(r'[\u0600-\u06FF]', s), s
    assert 'ﷺ' not in s, s
    prof = 0
    for ch in s:
        if ch == '(':
            prof += 1
            assert prof <= 1, s
        elif ch == ')':
            prof -= 1

# Cibles 16805
C_16805 = [
    frag('16805', r"il a six commentaires.*?al-rabbānī"),
    frag('16805', r"sur le commentaire d’Abū.*?d’al-ʿIrāqī"),
    frag('16805', r"né en 97 H.*?soixante-trois ans"),
    frag('16805', r"\[C’est lui.*?236\.\]"),
]
# Cibles 16806
C_16806 = [
    frag('16806', r"Le Noble Coran.*?\."),
    frag('16806', r"Tafsīr.*?al-Dimashqī"),
    frag('16806', r"Ṣaḥīḥ d’al-Bukhārī.*?al-Bukhārī \([^)]*\)"),
    frag('16806', r"sur le commentaire d’Abū.*?al-rabbānī"),
]

ENTRIES = {
    "16805": {
        "resume": ("Cette unité liste les notices biographiques des figures citées dans les leçons du "
                   "Tawḥīd@@Tawḥīd@@ : douze ulémas et imams, depuis al-Manūfī@@al-Manūfī@@, auteur du "
                   "commentaire retenu, jusqu’à Ibn ʿAṭiyya@@ʿAṭiyya@@, l’exégète de Grenade. Chaque notice "
                   "donne le nom, l’école, les œuvres célèbres et la date du décès, pour ancrer la chaîne des "
                   "commentateurs de la Risāla@@Risāla@@."),
        "notes": [
            {"cible": C_16805[0],
             "note": ("La première notice présente al-Manūfī@@al-Manūfī@@, l’auteur du commentaire adopté pour ce "
                      "livre : six commentaires de la Risāla@@Risāla@@ à son actif, dont le plus célèbre est "
                      "Kifāyat@@Kifāyat@@ al-ṭālib@@al-ṭālib@@ al-rabbānī@@al-rabbānī@@, plus d’autres œuvres, et "
                      "la date du décès, 939 H. Le portrait se réduit au nécessaire : nom complet, œuvre de "
                      "référence, année ; méthode reprise par toutes les notices suivantes.")},
            {"cible": C_16805[1],
             "note": ("Al-ʿAdawī@@Al-ʿAdawī@@ est présenté comme malikite établi en Égypte, connu comme "
                      "al-Ṣaʿīdī@@al-Ṣaʿīdī@@ : ses nombreux ouvrages incluent une ḥāshiya@@ḥāshiya@@ sur le "
                      "commentaire laissé par Abū@@Abū@@ l-Ḥasan@@l-Ḥasan@@ et une autre sur l’Alfiyya par "
                      "al-ʿIrāqī@@al-ʿIrāqī@@. Le terme glose éclaire le genre : la ḥāshiya commente un "
                      "commentaire, chaîne savante que l’élève découvre entre le manuel, la Risāla@@Risāla@@ et "
                      "la tradition.")},
            {"cible": C_16805[2],
             "note": ("Sufyān@@Sufyān@@ al-Thawrī@@al-Thawrī@@ est la seule figure datée à la naissance comme au "
                      "décès : né en 97 H à Kūfa@@Kūfa@@, en Irak, mort en 161 H à soixante-trois ans. Le manuel "
                      "le donne comme imâm célèbre de la génération des suiveurs des Suivants, pris pour modèle. "
                      "Cette notice soutient la leçon sur la hiérarchie des générations, où l’élève apprend à "
                      "situer chaque figure.")},
            {"cible": C_16805[3],
             "note": ("Al-Ḍarīr@@Al-Ḍarīr@@, originaire de Saraqusṭa@@Saraqusṭa@@ (Saragosse), en Andalus, établi "
                      "à Marrakech, reçoit une note éditoriale : le vers de la leçon dix-neuf le vise, "
                      "identification documentée dans Al-Tanbīh@@Al-Tanbīh@@ wa-l-irshād@@wa-l-irshād@@, page "
                      "236. Le manuel relie ainsi la notice à une leçon précise du livre ; l’élève apprend "
                      "qu’une figure citée se retrouve par son œuvre et son époque.")},
        ],
        "points": [
            ("Douze notices se lisent comme un répertoire : nom, école, œuvres, date du décès en années de "
             "l’hégire, rien de plus."),
            ("Les dates courent de 422 H pour le qāḍī@@qāḍī@@ ʿAbd@@ʿAbd@@ al-Wahhāb@@al-Wahhāb@@ à 1241 H pour "
             "al-Ṣāwī@@al-Ṣāwī@@, sur cinq siècles de commentaire."),
            ("Chaque notice se limite aux éléments donnés : le manuel ne complète ni les biographies ni les "
             "listes d’œuvres."),
        ],
        "vocabulaire": [
            {"translit": "tarājim", "fr": "notices biographiques des savants", "ar": ""},
            {"translit": "Kifāyat", "fr": "suffisance : titre du commentaire principal du livre", "ar": ""},
            {"translit": "ḥāshiya", "fr": "glose savante apposée à un commentaire", "ar": ""},
            {"translit": "qāḍī", "fr": "juge", "ar": ""},
            {"translit": "ʿārif", "fr": "connaisseur de Dieu par expérience spirituelle", "ar": ""},
            {"translit": "ḥāfiẓ", "fr": "traditionniste gardien des hadiths", "ar": ""},
            {"translit": "tafsīr", "fr": "exégèse du texte coranique", "ar": ""},
            {"translit": "ustādh", "fr": "maître, professeur", "ar": ""},
        ],
    },
    "16806": {
        "resume": ("Le manuel liste les sources et références des leçons du Tawḥīd@@Tawḥīd@@ : le Noble Coran en "
                   "transmission de Warsh, des livres de croyance, d’exégèse et de hadith, et des commentaires "
                   "de la Risāla@@Risāla@@. Chaque entrée nomme l’auteur, l’éditeur et la date ; une note sur le "
                   "muṣḥaf@@muṣḥaf@@ maghrébin explique les écarts de numérotation des versets."),
        "notes": [
            {"cible": C_16806[0],
             "note": ("La première source est le Noble Coran, en transmission de Warsh ʿan@@ʿan@@ "
                      "Nāfiʿ@@Nāfiʿ@@, selon le décompte du muṣḥaf@@muṣḥaf@@. Le manuel précise que le muṣḥaf de "
                      "référence est le muṣḥaf maghrébin, d’où les écarts de numérotation des versets par "
                      "rapport au décompte de Ḥafṣ@@Ḥafṣ@@, documentés au fil des leçons ; les textes cités "
                      "suivent la leçon du corpus. L’élève comprend ainsi pourquoi les numéros diffèrent "
                      "parfois.")},
            {"cible": C_16806[1],
             "note": ("L’exégèse repose sur trois titres : le Tafsīr@@Tafsīr@@ de Ibn Kathīr@@Kathīr@@, donné "
                      "avec son éditeur et sa date ; al-Jāmiʿ@@al-Jāmiʿ@@ li-aḥkām@@li-aḥkām@@ "
                      "al-Qurʾān@@al-Qurʾān@@ par al-Qurṭubī@@al-Qurṭubī@@ ; et Al-Muḥarrar@@Al-Muḥarrar@@ "
                      "al-wajīz@@al-wajīz@@ d’Ibn ʿAṭiyya@@ʿAṭiyya@@, présent aussi dans les notices. Chaque "
                      "entrée porte ses coordonnées, Beyrouth ou Dār@@Dār@@ Ṭayba@@Ṭayba@@, pour apprendre à "
                      "citer précisément.")},
            {"cible": C_16806[2],
             "note": ("Les recueils de hadith forment le bloc le plus fourni : le Ṣaḥīḥ@@Ṣaḥīḥ@@ signé "
                      "al-Bukhārī@@al-Bukhārī@@ et le Ṣaḥīḥ Muslim avec leurs éditions datées ; les Sunan de "
                      "Abū@@Abū@@ Dāwūd@@Dāwūd@@ et de l’imam al-Tirmidhī@@al-Tirmidhī@@ ; Al-Sunan "
                      "al-kubrā@@al-kubrā@@ par al-Bayhaqī@@al-Bayhaqī@@ et Al-Mustadrak ʿalā@@ʿalā@@ "
                      "l-ṣaḥīḥayn@@l-ṣaḥīḥayn@@ par al-Ḥākim@@al-Ḥākim@@, avec les éditeurs scientifiques "
                      "nommés. L’élève voit ainsi le socle hadithique des leçons.")},
            {"cible": C_16806[3],
             "note": ("Les commentaires de la Risāla@@Risāla@@ jalonnent la liste : la ḥāshiya@@ḥāshiya@@ "
                      "d’al-ʿAdawī@@d’al-ʿAdawī@@ sur le commentaire laissé par Abū@@Abū@@ "
                      "l-Ḥasan@@l-Ḥasan@@, les commentaires de Zarrūq@@Zarrūq@@ et de Qāsim@@Qāsim@@ "
                      "al-Tanūkhī@@al-Tanūkhī@@, et Kifāyat@@Kifāyat@@ al-ṭālib@@al-ṭālib@@ "
                      "al-rabbānī@@al-rabbānī@@ lui-même. Autour, la Jawharat al-tawḥīd@@al-tawḥīd@@ par "
                      "Ibrāhīm@@Ibrāhīm@@ al-Laqānī@@al-Laqānī@@, les livres de croyance par "
                      "al-Maqqarī@@al-Maqqarī@@ et par al-Ḍarīr@@al-Ḍarīr@@, plus les lexiques : l’élève "
                      "identifie chaque outil employé en classe.")},
        ],
        "points": [
            ("La première source est le Noble Coran en transmission de Warsh, ce qui explique les écarts de "
             "numérotation avec le décompte de Ḥafṣ@@Ḥafṣ@@."),
            ("Chaque référence donne auteur, éditeur, lieu et année : l’élève s’entraîne à citer les livres avec "
             "leurs coordonnées."),
            ("La liste réunit exégèse, recueils de hadith, livres de croyance, lexiques et commentaires de la "
             "Risāla@@Risāla@@, sans ajouter aucun titre absent du manuel."),
        ],
        "vocabulaire": [
            {"translit": "muṣḥaf", "fr": "copie codifiée du Coran selon un décompte", "ar": ""},
            {"translit": "Warsh", "fr": "lecture coranique médinoise, base du muṣḥaf maghrébin", "ar": ""},
            {"translit": "Ḥafṣ", "fr": "lecture coranique dont le décompte domine en Orient", "ar": ""},
            {"translit": "Ṣaḥīḥ", "fr": "recueil de hadiths réputé authentique", "ar": ""},
            {"translit": "Sunan", "fr": "recueil de hadiths classé par chapitres de droit", "ar": ""},
            {"translit": "ḥāshiya", "fr": "glose savante apposée à un commentaire", "ar": ""},
            {"translit": "matn", "fr": "texte de base mémorisé, ici celui de la Risāla", "ar": ""},
            {"translit": "Al-Mustadrak", "fr": "recueil qui vient compléter les deux recueils authentiques", "ar": ""},
        ],
    },
}

# --- auto-contrôles avant écriture ---
for doc, e in ENTRIES.items():
    check(e['resume'])
    w = wc(e['resume'])
    print(doc, 'resume', w)
    assert 25 <= w <= 75
    for i, n in enumerate(e['notes']):
        check(n['note'])
        wn = wc(n['note'])
        print(doc, f'notes[{i}]', wn, '| cible:', n['cible'][:50], '…')
        assert 35 <= wn <= 90, (doc, i, wn)
        plain_ok = any(n['cible'] in l for l in lines(doc))
        assert plain_ok, (doc, i, 'cible hors plain')
    for i, p in enumerate(e['points']):
        check(p)
        wp = wc(p)
        print(doc, f'points[{i}]', wp)
        assert 8 <= wp <= 25, (doc, i, wp)
    trs = [v['translit'] for v in e['vocabulaire']]
    assert len(trs) == 8 and len(set(trs)) == 8
    for t in trs:
        assert t in LEX, t
    for v in e['vocabulaire']:
        check(v['fr'])

OUT.write_text(json.dumps(ENTRIES, ensure_ascii=False, indent=1) + '\n', 'utf-8')
print('ÉCRIT :', OUT)
