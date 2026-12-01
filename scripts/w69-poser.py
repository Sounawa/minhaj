#!/usr/bin/env python3
"""W69 : pose des 12 leçons pilotes IA-4 — tafsir-3es 616-620 (al-Taḥrīm) puis
tafsir-tanawi-3 226-232 (al-Kahf) + matrice + registre + worklog. 2 commits, poussés ensuite."""
import json, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
WL = f'{CLONE}/worklog-ia3.md'
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
L = []

def pose(book, did, path):
    d = json.load(open(f'{CLONE}/content/books/{book}.json', encoding='utf-8'))
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    assert x.get('pdfOnly') and not x.get('html') and not x.get('htmlFr'), f'{did} état inattendu'
    x['htmlFr'] = open(path, encoding='utf-8').read()
    json.dump(d, open(f'{CLONE}/content/books/{book}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    L.append(f'{book}/{did}: htmlFr posé ({len(x["htmlFr"])} car)')

def matrice(did, note):
    m = open(MAT, encoding='utf-8').read()
    i = m.index(did)
    j = m.index('\n', i)
    ligne = m[m.rindex('\n', 0, i) + 1:j]
    parts = [p.strip() for p in ligne.split('|')]
    assert parts[5] == 'local', f'{did}: {parts[5]}'
    parts[5] = 'prete'
    parts[6] = note
    m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append(f'matrice {did}: local → prete')

SRC_T3 = 'pilote IA-4 : al-Tashīl éd. al-Arqam vol.2 (Shamela 23626, contre-éd. Ṭayba 30186) ; fascicules habous 2024 morts'
SRC_K = 'pilote IA-4 : al-Muḥarrar al-Wajīz éd. DKI 1422 H t.3 (Shamela=Turath 23632)'

# ---- commit A : tafsir-3es 616-620 ----
A = [('pdf-mut23h36-616', 1875), ('pdf-mut23h36-617', 1637), ('pdf-mut23h36-618', 1848),
     ('pdf-mut23h36-619', 1923), ('pdf-mut23h36-620', 2174)]
for did, n in A:
    pose('tafsir-3es', did, f'/home/z/my-project/work/w69-3es-{did.split("-")[-1]}.htmlfr.html')
for did, n in A:
    matrice(did, f'livrée W69 ({SRC_T3} ; htmlFr {n} car, QA PASS)')
g('add', 'content/books/tafsir-3es.json', 'scripts-translate/MATRICE-SOURCES.md')
c = g('commit', '-m', 'ia-3: tafsir-3es leçons 616-620 (al-Taḥrīm 5-12, leçons 24-28) — pilote IA-4 intégré, '
      'htmlFr harmonisés registre leçons الشورى, QA PASS x5 (versets vérifiés quran-cache 66:5-12) ; matrice '
      'local→prete x5 ; fascicules habous morts, source al-Tashīl al-Arqam ; poussé avec token fourni')
L.append('commit A: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else str(c.stderr[:100])))

# ---- commit B : tafsir-tanawi-3 226-232 ----
B = [('pdf-mut23h2u-226', 9884, 'pp. 494-496'), ('pdf-mut23h2u-227', 9492, 'pp. 496-498'),
     ('pdf-mut23h2u-228', 13825, 'pp. 498-500'), ('pdf-mut23h2u-229', 7522, 'pp. 500-502'),
     ('pdf-mut23h2u-230', 10891, 'pp. 502-505'), ('pdf-mut23h2u-231', 7993, 'pp. 505-506'),
     ('pdf-mut23h2u-232', 5051, 'pp. 506-507')]
for did, n, pp in B:
    pose('tafsir-tanawi-3', did, f'/home/z/my-project/work/w69-tanawi3-{did.split("-")[-1]}.htmlfr.html')
for did, n, pp in B:
    note = f'livrée W69 ({SRC_K} {pp} ; htmlFr {n} car, QA PASS)'
    if did.endswith('232'):
        note += ' ; PARTIEL : couvre le v.21 seulement (titre JSON 21-24), v.22-24 à compléter'
    matrice(did, note)

r = json.load(open(REG, encoding='utf-8'))
for book, dids in [('tafsir-3es', [d for d, _ in A]), ('tafsir-tanawi-3', [d for d, _, _ in B])]:
    for did in dids:
        tag = f'{book}/{did}'
        if tag not in r['hand']:
            r['hand'].append(tag)
json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'registre IA-3: hand {len(r["hand"])}')

wl = open(WL, encoding='utf-8').read()
assert 'W69 (2026-11-28)' not in wl
entree = ('\n- W69 (2026-11-28) : **intégration des 8 pilotes IA-4 fournis par l\'utilisateur** (upload/ '
          'ia4-pilote-tafsir-*.md, récupérés hors sandbox) — docIds prédits par IA-4 vérifiés exacts dans le repo. '
          '**A. tafsir-3es 616-620 posées** (al-Taḥrīm 5-12, leçons 24-28 du livre — complément du livre, il '
          'restera 621 فهرس الأعلام et 622 المصادر en rédaction) : htmlFr IA-4 harmonisés au registre des leçons '
          'الشورى/الطلاق (h1/dl/intro — leçon N du livre — /h2 Le verset — Les versets —/h2 Le commentaire (tafsīr) '
          '/ligne finale ; « paix et bénédictions sur lui » → « que la prière et la paix de Dieu soient sur lui » ; '
          'al-Zamakhshari → al-Zamakhsharī ; coquilles corrigées : ʿAlī ibn Abī Ṭābib → Ṭālib, « que Dieu soit '
          'satisfait d\'eux » → « que Dieu l\'agrée », phrase ʿAqīl restructurée) ; versets 66:5-12 vérifiés au '
          'cache ; htmlFr courts (1.6-4.1k car — traduction seule du Tashīl, fascicules morts) ; source consignée '
          'en intro (al-Arqam vol.2 pp.391-393). **B. tafsir-tanawi-3 226-232 posées** (al-Kahf 1-24, leçons 1-7 '
          'du livre — premières leçons posées de ce livre) : convention docId réelle pdf-mut23h2u-22N (le pilote '
          'présumait pdf-<prefix>-<n> ; vérifiée avant écriture) ; htmlFr = traduction continue du Muḥarrar al-Wajīz '
          '(versets en tête puis commentaire) ; format h1 + h2 Les versets + h2 Le commentaire (tafsīr) ; source en '
          'intro (éd. DKI 1422 H, t.3, pp.494-507) ; **232 PARTIEL : le pilote couvre le v.21 seul alors que le '
          'titre JSON = 21-24 — note publique ajoutée en fin de leçon + réserve matrice ; v.22-24 à compléter**. '
          'htmlAr demandé par les pilotes NON transcrit (zone R777 : htmlFr seule, pdfOnly conservé, html absent — '
          'consigné ; transcription mot à mot du Muḥarrar possible en chantier ultérieur si le propriétaire la '
          'souhaite). Limites IA-4 consignées : raccords « [...] » (leçon 1 pp.495-496 ; leçon 5 pp.504-505) ; '
          'bornes des extraits du fascicule non vérifiables (habous mort) ; noms des Sept Dormants translittérés '
          'sous réserve (leçon 3) ; gloses poétiques approximatives (leçon 5) ; Badusis / mont des Assemblées sous '
          'réserve (leçon 6). QA PASS x12 (0 arabe, guillemets et balises appariés). Reste du pilote tahrim : '
          'audit doublons الشورى (9 entrées, GARDE-DOUBLON) ; 621-622 en rédaction ; puis tajwid-3es selon matrice. '
          'Registre : hand 63. Suivant : tafsir-3es/590 (pipeline normal, al-Shūrā 5-7, caches pp.18-21).')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W69 consigné')

g('add', 'content/books/tafsir-tanawi-3.json', 'scripts-translate/MATRICE-SOURCES.md',
  'scripts-ia3/savant-registry-ia3.json', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: tafsir-tanawi-3 leçons 226-232 (al-Kahf 1-24, leçons 1-7) — pilote IA-4 intégré, '
      'htmlFr formatés, QA PASS x7 ; 232 PARTIEL (v.21, v.22-24 à compléter) ; matrice local→prete x7 ; registre '
      'IA-3 hand 63 ; worklog W69 ; poussé avec token fourni')
L.append('commit B: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else str(c.stderr[:100])))
L.append('HEAD: ' + g('log', '--oneline', '-2').stdout.strip().replace('\n', ' | ')[:150])
open('/home/z/my-project/work/w69-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
