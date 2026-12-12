#!/usr/bin/env python3
"""R836 — deux chantiers sur le générateur minhaj (worktree) :
1. Commentaire pédagogique : replié PAR DÉFAUT sur toutes les pages
   (y compris les pages « commentaire » et sans résumé) et l'encart
   « L'essentiel » vit DANS le bloc pliable — plus aucune section de
   commentaire visible d'office dans le cours.
2. Transcription phonétique uniformisée sur le tableau du site :
   lettres germaniques ǧ ḫ š ġ ḏ → j kh sh gh dh (ainsi qu'en capitale),
   et les rares mots écrits avec « ch » → « sh ». Normalisation au rendu :
   les sources ne sont jamais altérées, tout contenu futur est couvert.
Chaque remplacement est vérifié."""
import sys

CHEMIN = '/home/z/my-project/minhaj/scripts/build-site.py'
s = open(CHEMIN, encoding='utf-8').read()
erreurs = []

def rep(old, new, attendu=1, note=''):
    global s
    n = s.count(old)
    if n != attendu:
        erreurs.append(f'{note or old[:40]!r} : {n} occurrence(s), {attendu} attendue(s)')
        return
    s = s.replace(old, new)

# 1. uniformiser_lettres : après enrober_fdqa, avant texte_commentaire_index
rep("""    morceaux.append(html[dernier:])
    return ''.join(morceaux)


def texte_commentaire_index(comm):""",
"""    morceaux.append(html[dernier:])
    return ''.join(morceaux)


# Conventions de transcription du site (tableau des 28 lettres) : le jīm
# s'écrit j, le khā' kh, le shīn sh, le ghayn gh, le dhāl dh — jamais les
# lettres germaniques ǧ ḫ š ġ ḏ.
_LETTRES_VERS_TABLE = (
    ('ǧ', 'j'), ('Ǧ', 'J'),
    ('ḫ', 'kh'), ('Ḫ', 'Kh'),
    ('š', 'sh'), ('Š', 'Sh'),
    ('ġ', 'gh'), ('Ġ', 'Gh'),
    ('ḏ', 'dh'), ('Ḏ', 'Dh'),
)
# Mots arabes rares transcrits avec « ch » français → « sh » (mots explicites,
# sans collision avec le français : char-, chaʿ-, chuʿ-, achwāṭ).
_MOTS_CH = (
    ('charrah', 'sharrah'), ('chaʿthā', 'shaʿthā'),
    ('chuʿanān', 'shuʿanān'), ('achwāṭ', 'ashwāṭ'),
)


def uniformiser_lettres(t):
    \"\"\"Uniformise la transcription sur le tableau du site, au rendu :
    ǧ→j, ḫ→kh, š→sh, ġ→gh, ḏ→dh (et capitales) plus les mots à « ch ».
    Sûr sur du texte français : ces lettres n'existent pas en français.\"\"\"
    for a, b in _LETTRES_VERS_TABLE:
        if a in t:
            t = t.replace(a, b)
    for a, b in _MOTS_CH:
        t = re.sub(r'\\b' + a + r'\\b', b, t)
        t = re.sub(r'\\b' + a.capitalize() + r'\\b', b.capitalize(), t)
    return t


def texte_commentaire_index(comm):""", 1, 'uniformiser_lettres')

# 2. enrober_fdqa applique l'uniformisation en tête (toutes les surfaces
#    qui l'appellent déjà sont couvertes d'un coup)
rep("""    des sources n'est jamais altéré.\"\"\"
    if '\\ufdfa' not in html:""",
"""    des sources n'est jamais altéré.\"\"\"
    html = uniformiser_lettres(html)
    if '\\ufdfa' not in html:""", 1, 'enrober+uniformiser')

# 3. carte de note (texte des notes ancrées et libres)
rep("""    return (f'{num_html}<span class="type {classe}">{libelle}</span>'
            f'<span class="note-txt">{balise_ar(esc(texte))}</span>')""",
"""    return (f'{num_html}<span class="type {classe}">{libelle}</span>'
            f'<span class="note-txt">{enrober_fdqa(balise_ar(esc(texte)))}</span>')""",
    1, 'note texte')

# 4. bandeau « L'essentiel » : résumé uniformisé
rep("""            f'<p>{balise_ar(esc(resume))}</p></div>{badge}</aside>')""",
"""            f'<p>{enrober_fdqa(balise_ar(esc(resume)))}</p></div>{badge}</aside>')""",
    1, 'bandeau résumé')

# 5. points « à retenir »
rep("""        items = ''.join(f'<li><span>{balise_ar(esc(p))}</span></li>' for p in points)""",
"""        items = ''.join(f'<li><span>{enrober_fdqa(balise_ar(esc(p)))}</span></li>' for p in points)""",
    1, 'points')

# 6. paragraphes d'explication
rep("""    paragraphes = [balise_ar(esc(str(p))).strip() for p in explication if str(p).strip()]""",
"""    paragraphes = [enrober_fdqa(balise_ar(esc(str(p)))).strip() for p in explication if str(p).strip()]""",
    1, 'explication')

# 7. vocabulaire : translit + fr uniformisés
rep("""            f'<td class="comm-v-tr">{esc(str(v.get("translit") or ""))}</td>'
            f'<td class="comm-v-fr">{balise_ar(esc(str(v.get("fr") or "")))}</td></tr>'""",
"""            f'<td class="comm-v-tr">{enrober_fdqa(esc(str(v.get("translit") or "")))}</td>'
            f'<td class="comm-v-fr">{enrober_fdqa(balise_ar(esc(str(v.get("fr") or ""))))}</td></tr>'""",
    1, 'vocabulaire')

# 8. avertissement
rep("""        parties.append(f'<p class="comm-avert">{balise_ar(esc(avert))}</p>')""",
"""        parties.append(f'<p class="comm-avert">{enrober_fdqa(balise_ar(esc(avert)))}</p>')""",
    1, 'avertissement')

# 9. index de recherche : texte uniformisé
rep("""    return texte_plain(' '.join(morceaux))""",
"""    return texte_plain(uniformiser_lettres(' '.join(morceaux)))""",
    1, 'index recherche')

# 10. contenu arabe de leçon (translittérations incrustées) — leçon en ligne
rep("""    html_ar = (lecon.get('htmlAr') or '').strip()""",
"""    html_ar = uniformiser_lettres((lecon.get('htmlAr') or '').strip())""",
    1, 'leçon arabe en ligne')

# 11. contenu arabe de leçon — page hors-ligne (repli intro sans htmlFr)
rep("""        contenu = enrober_fdqa(it['htmlFr']) or f'<div class="intro-arabe" dir="rtl" lang="ar">\\n{it["htmlAr"]}\\n</div>'""",
"""        contenu = enrober_fdqa(it['htmlFr']) or (f'<div class="intro-arabe" dir="rtl" lang="ar">'
                                                 f'\\n{uniformiser_lettres(it["htmlAr"])}\\n</div>')""",
    1, 'hors-ligne arabe')

# 12. bloc de fin : signature (comm, notes_libres, bandeau_html) + docstring
rep("""def section_commentaire_html(comm, notes_libres=()):
    \"\"\"Bloc de fin du commentaire pédagogique : à retenir (checklist),
    notes restées sans ancre (cartes libres), explication, vocabulaire et
    avertissement — le bandeau « L’essentiel » vit au-dessus du texte.\"\"\"""",
"""def section_commentaire_html(comm, notes_libres=(), bandeau_html=''):
    \"\"\"Bloc de fin du commentaire pédagogique : à retenir (checklist),
    notes restées sans ancre (cartes libres), explication, vocabulaire et
    avertissement — le bandeau « L’essentiel » vit DANS le bloc pliable,
    replié par défaut sur toutes les pages.\"\"\"""", 1, 'signature section')

# 13. contenu_avec_commentaire : plus de bandeau déployé hors du pliable
rep("""    bandeau = bandeau_essentiel_html(comm, len(notes), n_ancrees)
    html_final = (bandeau + '\\n' + html_marque) if bandeau else html_marque
    bloc = section_commentaire_html(comm, libres)""",
"""    bandeau = bandeau_essentiel_html(comm, len(notes), n_ancrees)
    html_final = html_marque
    bloc = section_commentaire_html(comm, libres, bandeau_html=bandeau)""",
    1, 'assemblage bandeau')

# 14. REPLIER partout : plus aucun dépliage automatique
rep("""    # Pliable sans réécriture : <details> autour du contenu existant ; ouvert
    # d'office quand le commentaire REMPLACE la leçon (mode « commentaire »)
    # ou quand il n'y a pas de bandeau « L'essentiel » (pas de résumé).
    ouvert = ' open' if (MODE_COMM == 'commentaire'
                         or not str(comm.get('resume') or '').strip()) else ''
    return (CSS_COMM + '\\n'""",
"""    # Pliable sans réécriture : <details> autour du contenu existant.
    # R836 : REPLIER PARTOUT — aucune section de commentaire déployée
    # d'office dans le cours, quel que soit le mode ou la présence d'un
    # résumé ; le sommaire du bloc annonce ce qu'il contient.
    ouvert = ''
    return (CSS_COMM + '\\n'""", 1, 'repli par défaut')

# 15. le bandeau « L'essentiel » entre dans le details, et le sommaire l'annonce
rep("""            '<summary><span class="signe" aria-hidden="true">✧</span> '
            'Commentaire pédagogique '
            '<span class="comm-ar" dir="rtl" lang="ar">شرح الدرس</span>'
            '<span class="indice">à retenir, notes libres, vocabulaire</span></summary>\\n'
            + '\\n'.join(parties) + '\\n</details>\\n</section>')""",
"""            '<summary><span class="signe" aria-hidden="true">✧</span> '
            'Commentaire pédagogique '
            '<span class="comm-ar" dir="rtl" lang="ar">شرح الدرس</span>'
            '<span class="indice">essentiel · à retenir · notes · vocabulaire</span></summary>\\n'
            + (bandeau_html + '\\n' if bandeau_html else '')
            + '\\n'.join(parties) + '\\n</details>\\n</section>')""",
    1, 'essentiel dans le pliable')

if erreurs:
    print('ÉCHECS :')
    for e in erreurs:
        print(' -', e)
    sys.exit(1)
open(CHEMIN, 'w', encoding='utf-8').write(s)
print('R836 : 15 éditions appliquées et vérifiées.')
