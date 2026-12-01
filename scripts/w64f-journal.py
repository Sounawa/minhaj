"""W64f : consigne la QA du corpus (script + journal) — bilan PASS 64 livres."""
import os

CLONE = '/home/z/my-project/push-work/minhaj'
SRC = '/home/z/my-project/scripts/w64-qa.py'
DST = f'{CLONE}/scripts-ia3/w64-qa.py'

assert os.path.exists(SRC)
with open(SRC, encoding='utf-8') as f:
    contenu = f.read()
with open(DST, 'w', encoding='utf-8') as f:
    f.write(contenu)
print('script copié :', DST, f'({len(contenu)} car)')

ENTRÉE = """
- W64f — QA globale du corpus PASS (64 livres, ~1800 entrées, script scripts-ia3/w64-qa.py) : intégrité JSON + RAID htmlFr + marqueurs + rendu site/sitemap tous verts ; AUCUN artefact à corriger — toutes les alertes initiales étaient des conventions documentées : (1) « *** »/« ** » = séparateurs d'hémistiche des vers (** = convention propre des livres mantiq-tanawi-1/taqtit-tanawi-1/tafsir-tanawi-1/2/faraid-tanawi-2, cohérent fr/ar ; *** = convention des 35 autres leçons) ; (2) « ***<br> » avant saut de ligne = variante de fin de vers ; (3) arabe hors balise rtl dans htmlFr non-strict = citations canoniques courtes, bandeaux du tirage (الفهم/ثانيا…), gloses lexicales (وَقَضَىٰ), bibliographies en arabe (fiqh-3es pdf-30), lexiques de lecture (hadith-tanawi-3 šufʿa/ġalq al-rahn) ; (4) entrées pdfOnly=True sans page rendue = leçons non reconstituées (lien PDF ministère) ; (5) htmlFr courts légitimes : tajwid-6ep 17597 (annexe tableau des lettres, 916 car), ulum-quran-2es 19288 (activité éducative, 1843 car) ; (6) hadith-2es slots pdf-2..31 = numérotation de leçons contiguë d'origine (30 leçons, décalage documenté : première leçon à la page 8 du PDF) ; (7) 3 titres bilingues documentés EXCEPT_TITRE : fiqh-3es pdf-27 (جبر), pdf-28 (ذمم/وجوه), hadith-tanawi-3 pdf-mut23h2n-8 (﴿تتمة﴾) ; (8) fiqh-2es : PASS strict sans réserve (30 entrées). La QA est réutilisable : python3 scripts-ia3/w64-qa.py <livre…|tous>.
"""
with open(f'{CLONE}/worklog-ia3.md', 'a', encoding='utf-8') as f:
    f.write(ENTRÉE)
print('worklog-ia3 : entrée W64f')
