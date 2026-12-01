# REPRISE-W64 — ÉTAT FINAL (fiqh-2es ACHÉVÉ 28/28 + QA corpus PASS)

Au 2026-11-27, fin W64f. Plus rien en attente sur le livre fiqh-2es ni sur la QA du corpus.

## QA globale du corpus (W64f) — PASS

- `scripts-ia3/w64-qa.py` (dans le repo, committé `1a2dd86a`, CI `cd8a6926`) : vérifie intégrité JSON, RAID htmlFr, marqueurs, rendu site/sitemap. Réutilisable : `python3 -I scripts-ia3/w64-qa.py <livre…>`.
- **Aucun artefact à corriger** dans les 64 livres (~1800 entrées). Conventions documentées dans le script (STRICTS, EXCEPT_TITRE) et dans worklog-ia3.md (entrée W64f) : séparateurs de vers `***`/`**`, arabe hors balise rtl = citations/bandeaux/gloses/bibliographies, pdfOnly sans page rendue, annexes courtes (tajwid-6ep 17597, ulum-quran-2es 19288), numérotation hadith-2es pdf-2..31, 3 titres bilingues (fiqh-3es pdf-27/28, hadith-tanawi-3 pdf-mut23h2n-8).

## État vérifié sur le remote (source de vérité)

- `content/books/fiqh-2es.json` : **30 entrées** — queue : pdf-25, pdf-26, pdf-27, **pdf-28**, 12164, 12431. Les 28 leçons sont posées ; 12164 et 12431 sont les pages de fin (index des savants / فهرس المراجع).
- Rendu CI **b3fa5aff** (après commit W64e `e3ea6f47`) : `site/livres/fiqh-2es/pdf-28.html` et `pdf-27.html` présents, sitemap à jour.
- Registres : `savant-registry.json` / `scripts-translate/savant-registry.json` contiennent pdf-28 ; `scripts-ia3/savant-registry-ia3.json` = 42 entrées (fiqh-2es/pdf-28 inclus).
- `worklog-ia3.md` : entrée W64e committée.
- Autre session : hadith-6ep achevé 29/29 (commit 0e636db0).

## Leçon 28 (pdf-28, pp. 218-224) — dernière leçon

- Titre : الإرضاع والحضانة والنفقة (L'allaitement, la garde et la pension alimentaire).
- Pas d'إعداد القبلي : dernière leçon du manuel, suivie du فهرس المراجع (p. 231).
- Source restaurée après recyclage : `work/fiqh2.pdf` = `content/textbooks-src/fiqh-2-iadadi_text.pdf` (offset 1:1 vérifié) ; texte extrait par couche `pdftotext` (`work/tl-p218..224.txt`).
- Réserves OCR consignées (segments censurés du tirage + versets altérés) ; matn الرسالة reconstitué avec témoin interne + matn standard.

## Méthode persistée

- Scripts : `/home/z/my-project/scripts/w64e-poser.py` (et w64-ocr.py) ; contenu l28 : `/home/z/my-project/work/f2-l28/{ar.html, part1.html}`.
- En cas de nouveau recyclage : re-cloner `https://github.com/Sounawa/minhaj.git` (public), tout l'état vérifié est sur le remote.

## Suite éventuelle (hors périmètre fiqh-2es)

- Vérifier les 28 rendus un à un côté contenu (ar/fr) si une passe QA globale est demandée.
- Livres suivants de la série si l'utilisateur poursuit (achhad-2es, etc.).
