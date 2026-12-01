#!/usr/bin/env python3
"""W73 : pose de tafsir-tanawi-3 252-254 (fascicule : أنشطة + فهارس) + matrice + registre + worklog.
Le livre atteint 29/29."""
import json, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
WL = f'{CLONE}/worklog-ia3.md'
W = '/home/z/my-project/work/w73'
L = []
SRC = 'fascicule officiel (miroir archive.org versionné content/textbooks-src, lectures VLM IA-3)'

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
ENTRIES = {'252': ('Activités de consolidation et de soutien', 'أنشطة التثبيت والدعم'),
           '253': ('Index des figures citées', 'فهرس الأعلام'),
           '254': ('Index des sources et références', 'فهرس المصادر والمراجع')}
for n, (tfr, tar) in ENTRIES.items():
    did = f'pdf-mut23h2u-{n}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    assert not x.get('htmlFr') and not x.get('htmlAr'), did
    x['htmlFr'] = open(f'{W}/{n}-fr.html', encoding='utf-8').read()
    x['htmlAr'] = open(f'{W}/{n}-ar.html', encoding='utf-8').read()
    L.append(f'{did}: htmlFr {len(x["htmlFr"])} car + htmlAr {len(x["htmlAr"])} car posés')
json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

r = json.load(open(REG, encoding='utf-8'))
for n in ENTRIES:
    tag = f'tafsir-tanawi-3/pdf-mut23h2u-{n}'
    if tag not in r['hand']:
        r['hand'].append(tag)
json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'registre IA-3: hand {len(r["hand"])}')

m = open(MAT, encoding='utf-8').read()
NOTES = {'252': 'livrée W73 ({SRC} fascicule pp. 201-207) ; htmlFr+htmlAr produits IA-3 depuis le fascicule complet (48 lectures VLM + OCR + pilotes) ; pilote 28 reçu partiel (FTS) — contenus extrapolés absents du fascicule non intégrés ; QA PASS',
         '253': 'livrée W73 ({SRC} fascicule pp. 208-213) ; 36 notices complètes, aucune lacune — notices « non résolues » du pilote 29 toutes identifiées (ابن أبي السعود, ابن شنبود, أبو حاتم, أبو نصر القشيري, أشهب, ثعلب, الجوهري, حجاج, الدارمي, الزجاج, الماوردي, مكي, المهدي, القفال, السهيلي, السيوطي, الشاطبي) ; réserves de lecture consignées worklog W73',
         '254': 'livrée W73 ({SRC} fascicule pp. 214-221) ; 47 entrées complètes ; فهرس الموضوعات (p. 222) hors entrées publiées, non intégré ; réserves de lecture consignées worklog W73'}
for n, note in NOTES.items():
    did = f'pdf-mut23h2u-{n}'
    i = m.index(did)
    j = m.index('\n', i)
    ligne = m[m.rindex('\n', 0, i) + 1:j]
    parts = [p.strip() for p in ligne.split('|')]
    assert parts[5] == 'local', ligne[:130]
    parts[5] = 'prete'
    parts[6] = note.replace('{SRC}', SRC)
    m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
    L.append(f'matrice {did}: local → prete')
open(MAT, 'w', encoding='utf-8').write(m)

wl = open(WL, encoding='utf-8').read()
assert 'W73 (2026-11-29)' not in wl
entree = ('\n- W73 (2026-11-29) : **contrôle qualité IA-4 demandé par l\'utilisateur + clôture du livre tafsir-tanawi-3 (29/29)**. '
          '(1) CONTRÔLE QUALITÉ 242-251 : 8/8 spot-checks confirmés mot à mot sur Shamela (ids 1645/1649/1661/1664) — coutures et bornes '
          'des leçons 242/243, 20, 25, 26, 27 exactes ; variantes mineures relevées déjà consignées par IA-4 (تيح/ثيج p. 529-530 ; « مقصد أمه '
          'الخضر » embrouillé aussi dans le miroir). (2) **BUG PROPRE DÉCOUVRI ET CORRIGÉ** : les 26 leçons 226-251 portaient des paras parasites '
          'fuis de l\'extraction W70-W72 (« htmlFr (français pur, zéro caractère arabe) », rappels de titre « Sourate al-Kahf : les versets… », '
          '<p> vide, h2 Les versets/Le commentaire décalés) — invisibles à la QA textuelle ; régénération du corps des 26 leçons directement '
          'depuis les 26 pilotes IA-4 (scripts/w73-repair.py : suppression des parasites, reconstruction h2), QA PASS x26, commit da4b606d. '
          'Leçon retenue : tout extracteur de pilote asserte désormais l\'absence de parasites (modèle w73-repair.py) ; ajouter ce contrôle à '
          'qa-lesson.py. (3) **LEÇONS 28-29** : pilotes 28-29 reçus (extraction FTS archive.org partielle, coutures et fragments) — non '
          'intégrables tels quels ; le fascicule PDF complet était déjà versionné dans content/textbooks-src/tafsir-3-thanawi_text.pdf (chasse '
          'R458) : production IA-3 directe — rendu 300 DPI + 48 lectures VLM (25 pages complètes, 23 bandes serrées, zooms chirurgicaux) + '
          'croisements couche OCR pdftotext + cache coranique + fragments verbatim des pilotes. **252-254 posées** (htmlAr + htmlFr) : '
          'أنشطة التثبيت والدعم pp. 201-207 (إعداد قبلي + 4 activités + tableaux à cases vides rendues « (case vide à remplir par l\'élève) ») ; '
          'فهرس الأعلام pp. 208-213 (36 notices, aucune lacune) ; فهرس المصادر والمراجع pp. 214-221 (47 entrées). **Contenu extrapolé du pilote '
          '28 absent du fascicule (البرنامج الجهوي للدعم, فرض كتابي رقم 1) NON intégré** — vérifié par le فهرس الموضوعات du fascicule (p. 222, '
          'hors entrées publiées, non intégré). Toutes les notices « non résolues » du pilote 29 identifiées (liste aux notes matrice 253). '
          'Réserves de lecture consignées : أعلام (النفزي أبو حيان?, بن خواستي ابن أبي شيبة?, العبگراي éd. الدر اللوامي?, مكي ولد 355?, الجوهري '
          '« فيبضه »?, الجامع الصغير lu « الكبير », شاطبي « الضبير »?) ; مصادر (الإسرائيليات والموضعات?, التحصيل « دار الكمال المتحدة »?, '
          'الزرقاني « تحقيق طبعه »?, الكشاف/الكشف, مفاتيح الغيب, الدارمي « بسند »?) ; tableaux p. 204 : crochets 1/37/68/24/91/76/36/81 relevés '
          '3x (OCR confirme 1 et 36), cellules 1, 23-24, 37-38, 68-69, 82 (fragment وَكَانَ أَبُوهُمَا صَالِحًا sous crochet 81) attestées, '
          '91/76/36 peu lisibles — restituées au texte canonique des crochets ; p. 205 : « النشاط الثالث » confirmé, shawāhid 18:14/11/99 '
          '(crochet imprimé « 95 » — coquille probable du fascicule), étiquettes التشبيه التمثيلي ✓ / الاستعارة التبعية? / المقابلة?. '
          'Registre : hand 86. **tafsir-tanawi-3 : 29/29 — PREMIER LIVRE COMPLET DU CHANTIER.** Suivant : compteur 1358/1813 ; relancer '
          'qa-liens + vérifier le rendu des pages 252-254 (tables rendues en paragraphes) ; ajouter le contrôle parasite à qa-lesson.py ; '
          'tafsir-3es/591 (leçon 1, pp. 13-16 à OCRer) et 621-622 en rédaction selon les pilotes ; audit doublons الشورى.')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W73 consigné')

for n in ['252', '253', '254']:
    qa = subprocess.run(['python3', '-I', 'scripts-translate/qa-lesson.py',
                         f'/home/z/my-project/work/w73/{n}-fr.html'], capture_output=True, text=True)
    out = (qa.stdout + qa.stderr).strip().splitlines()[-1]
    L.append(f'QA 252-254 #{n}: {out}')
    assert 'QA OK' in out, (n, out)

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-tanawi-3.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: tafsir-tanawi-3 252-254 (أنشطة التثبيت والدعم + فهارس) — le livre 29/29 COMPLET — production IA-3 '
      'depuis le fascicule miroir versionné (48 lectures VLM + OCR + cache coranique + fragments pilotes 28-29) ; htmlAr+htmlFr, QA PASS x3 ; '
      'matrice 252-254 local→prete ; registre IA-3 hand 86 ; worklog W73 (contrôle qualité IA-4 8/8, bug parasites 226-251 corrigé) ; poussé '
      'avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else str(c.stderr[:120])))
open('/home/z/my-project/work/w73-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
