#!/bin/bash
# veille-republication.sh — R894 (2026-12-31) : sonde de REPUBLICATION du curriculum.
# Contexte (vérification R894, 1009 sources sondées) : le portail est revenu (accueil +
# sitemap 200) mais la section officielle التعليم العتيق répond « en construction » et
# 100 % des sources curriculum enregistrées (185 pages d'arbre + 816 PDF /images/*) restent 404.
# Le VRAI signal de reprise du ravitaillement = l'apparition de liens كتب/دروس/PDF sur
# les pages de la section. À lancer À CHAQUE TOUR avec veille-portail.sh.
# Sortie : ligne REPUB|…|verdict ; détail dans scripts-translate/republication-rapport.txt
# NB : ces pages répondent 522 en direct sandbox (blocage IP constaté R894, la page charge
# côté serveur) — si code=522, contre-sonder côté serveur (WebFetch) avant conclusion.

RAPPORT="/home/z/my-project/minhaj-repo/scripts-translate/republication-rapport.txt"
H="https://www.habous.gov.ma/"

echo "== SONDE REPUBLICATION — $(date -u '+%Y-%m-%d %H:%M UTC') ==" | tee "$RAPPORT"

sonder() {
  local nom="$1" url="$2"
  local body rc
  body=$(curl -ksSL --max-time 40 -A "Mozilla/5.0 (X11; Linux x86_64)" -w "\n%{http_code}" "$url" 2>/dev/null)
  rc=$?
  local code taille liens
  code=$(echo "$body" | tail -1)
  taille=$(echo "$body" | wc -c)
  liens=$(echo "$body" | grep -oE 'href="[^"]+"' | grep -ciE 'pdf|%D9%83%D8%AA%D8%A8|%D8%AF%D8%B1%D9%88%D8%B3|كتب|دروس' || true)
  echo "$nom|code=$code|octets=$taille|liens_curriculum=$liens" | tee -a "$RAPPORT"
  echo "$body" | grep -oE 'href="[^"]+"' | grep -iE 'pdf|كتب|دروس' | head -8 >> "$RAPPORT" 2>/dev/null
  [ "$code" = "200" ] && [ "$liens" -gt 0 ] && return 0
  return 1
}

u_atiq="$H%D9%85%D9%88%D8%A7%D9%82%D8%B9-%D8%A7%D9%84%D9%88%D8%B2%D8%A7%D8%B1%D8%A9/%D8%A7%D9%84%D8%AA%D8%B9%D9%84%D9%8A%D9%85-%D8%A7%D9%84%D8%B9%D8%AA%D9%8A%D9%82-%D9%88%D9%85%D8%AD%D9%88-%D8%A7%D9%84%D8%A3%D9%85%D9%8A%D8%A9"
u_bib="$H%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9"

r1=0; r2=0
sonder "SOUSSITE-ATEIQ" "$u_atiq" && r1=1
sonder "BIBLIOTHEQUE"    "$u_bib" && r2=1

if [ "$r1" = "1" ] || [ "$r2" = "1" ]; then
  echo "REPUB|REPUBLIE|des liens curriculum sont apparus — lancer le re-crawl (SOLUTION-OUVRAGES.md §2)" | tee -a "$RAPPORT"
  exit 10
else
  echo "REPUB|EN-CONSTRUCTION|aucun lien curriculum détecté (curriculum non republié — R894) ; si code=522 : blocage sandbox, contre-sonder côté serveur" | tee -a "$RAPPORT"
  exit 0
fi
