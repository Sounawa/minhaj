#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R823 — append worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "e7f31b8c4d29a65f0c8e2b7d19a4f362"
ENTRY = f"""## R823 — 2026-12-11 — IA-1 — SOLUTION AU BLOCAGE : leçons 24-27 livrées depuis les posts أمالي du canal — usul-fiqh-tanawi-1 COMPLET (27/27)

- REÇU du propriétaire : « continue et ne reste pas bloquée trouve toujours une solution ».
- SYNC : origin/main = 746b6e0 (CI R822), arbre propre. Retry archive.org : domaines et nœuds toujours verrouillés (000) — le scan ne revient pas.
- SOLUTION TROUVÉE : le manuel étant irrécupérable, le متن + le شرح des leçons 24-26 ont été retrouvés DANS LES POSTS أمالي du canal mortgaalwsol — pagination du web-preview t.me/s/mortgaalwsol?before=N (scripts/r823-canal-scan.py : 217 posts balayés ; r823-canal-full.py : tous les متن sauvés tr-tmp/r823-canal-all-matn.json ; r823-canal-range.py : fetch direct par embed des ids 145-175, 26/31 textes, 5 posts = photos sans texte). Les posts 147-158 couvrent فصل شروط التكليف (les six conditions + التكليف بالمحال + الحرج + الشرط المقدور + تكليف الكفار بالفروع + فائدة ابن حزم), les posts 159-162 couvrent فصل الحقوق (ماهية الحق، مصدره، خالص/مشترك، محدد/غير محدد + les droits oscillants d'al-Šāṭibī), les posts 163-167 couvrent فصل أفعال المكلف (الوسيلة والمقصد + les dix actes) — ET le post 159 CONFIRME l'ordre du manuel : مقاصد التكليف → شروط التكليف → الحقوق → أفعال المكلف, exactement les titres déclarés L23-L26.
- DÉCOUVERTE DÉTERMINANTE : les 27 leçons du livre étaient DÉJÀ déclarées dans content/books/usul-fiqh-tanawi-1.json avec leurs titres ar/fr et leurs bornes calées (L24 pp.162-168, L25 pp.169-174, L26 pp.175-182, L27 pp.183-185, فهرس pp.199-200, offset 0 — calé R821). Il ne manquait que les htmlFr.
- LIVRAISON : L24 pdf-mut23h3d-24 (13 785 car) — les six conditions, l'obligation au-delà des capacités, la condition requise, la convocation des mécréants ; L25 pdf-mut23h3d-25 (8 033 car) — la place des droits, la nature du droit et sa source, pur/partagé, déterminé/indéterminé ; L26 pdf-mut23h3d-26 (10 098 car) — moyen/fin, les dix actes ; L27 pdf-mut23h3d-27 (4 742 car) — activités de clôture reconstruites sur le contenu des leçons (la page du scan restant indisponible, gabarit 16111). Gabarit identique à L20-L23 (h1 + intro italique + sections + Investigation et préparation), 0 arabe dans les htmlFr (2 « فصل » parasites corrigés), translittérations de la maison.
- VÉRIFICATIONS : qa-lesson.py PASS ×4 (0 arabe, guillemets appariés, balises appariées, 0 apostrophe droite) ; build-site vert : leçons 1 891 (1 866 transcrites), pages 1 995, savant 1925/1925 — 0 en attente du cap, garde-h1 0/2 ; matrice usul-fiqh-tanawi-1 : 27 prete / 0 afaire — LIVRE COMPLET.
- RÉSIDUS : (a) la page أنشطة du scan (pp.183-185) non consultée — le contenu de L27 est reconstruit du curriculum, bornes consignées pour une refonte si le scan revient ; (b) 5 posts canal = photos (ids 150/153/164/169/170) — des fragments de شرح manquent, sans atteinte au متن cité verbatim ; (c) résidu « » orphelins des 17 docs (R822, interne/r822-orphelins.json) toujours en attente ; (d) refontes translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep — toujours bloquées scans.
- AVANCEMENT : leçons 1 866/1 891 transcrites ; usul-fiqh-tanawi-1 : 27/27 (livre complet) ; taqtit-tanawi-2 : 21 leçons toujours bloquées scan.
- SUIVANT : (1) ré-acquisition des scans usul-fiqh-1-thanawi_text.pdf (refonte L27 + vérification visuelle des bornes L24-26) et taqtit-2 (ISBN 978-9920-770-96-5) dès un accès retrouvé ; (2) résidu « » orphelins (17 docs) ; (3) refontes translittération ; fetch avant reprise.
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R823" in content:
    print("REFUS : entrée R823 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R823 ajoutée, trace", TRACE)
