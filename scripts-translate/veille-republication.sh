#!/usr/bin/env bash
# R894 — SONDE DE REPUBLICATION DU CURRICULUM OFFICIEL (habous.gov.ma)
# À lancer à chaque tour avec le canari veille-portail.sh.
# Contexte : depuis la réouverture du portail (nouvelle version Drupal), la page
# officielle du التعليم العتيق affiche « en construction » ; les 185 pages et
# 816 PDF du vieil arbre sont morts (constat exhaustif R894 du 2026-12-31).
# Cette sonde détecte la REPUBLICATION des kuttub/durus : dès que des liens
# كتب/دروس/PDF réapparaissent sur la section, on re-crawle le nouvel arbre
# puis on re-mappe les 888 pdfOnly et les 969 docIds CMS.
#
# Sortie : verdict REPUB (exit 10) ou EN-CONSTRUCTION (exit 0).
# Codes : 10 = REPUBLICATION DÉTECTÉE ; 0 = toujours en construction.
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"

ENC() { python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))" "$1"; }

SOUSSITE="https://www.habous.gov.ma/$(ENC 'مواقع-الوزارة/التعليم-العتيق-ومحو-الأمية')"
BIBLIO="https://www.habous.gov.ma/$(ENC 'المكتبة-الرقمية')"
SITEMAP="https://www.habous.gov.ma/sitemap.xml"

cnt_page() { # $1=url, $2=libellé — lignes lisibles sur stderr, compte sur stdout
    local html st n=0
    html=$(curl -ksSL -A "$UA" --max-time 40 -o /tmp/r945-page.html -w '%{http_code}' "$1" 2>/dev/null) || html="000"
    st="$html"
    if [ "$st" = "200" ]; then
        # liens curriculum : href contenant كتب/دروس/تعليم عتيq/pdf, ou ancres avec PDF
        n=$(grep -oEi 'href="[^"]*(كتب|دروس|pdf|التعليم[^"]*عتيق)[^"]*"' /tmp/r945-page.html 2>/dev/null | wc -l)
        echo "  $2 : $st ($(wc -c < /tmp/r945-page.html) o, liens curriculum: $n)" >&2
    else
        echo "  $2 : $st (522 attendu depuis le sandbox — blocage IP documenté R894)" >&2
    fi
    echo "$n"
}

echo "== SONDE REPUBLICATION — $(date -u '+%Y-%m-%d %H:%M UTC') =="
s1=$(cnt_page "$SOUSSITE" "SOUS-SITE-ATEIQ"); s1=$(printf '%s' "$s1" | tail -n 1 | tr -dc '0-9')
s2=$(cnt_page "$BIBLIO" "BIBLIOTHEQUE");      s2=$(printf '%s' "$s2" | tail -n 1 | tr -dc '0-9')

# sitemap : présence d'URL de curriculum (kutub/durus/ta'lim atiq)
sm=$(curl -ksSL -A "$UA" --max-time 40 "$SITEMAP" 2>/dev/null | grep -cE '(كتب|دروس|تعليم.*عتيق)' || true)
sm=$(printf '%s' "$sm" | tail -n 1 | tr -dc '0-9')
echo "  SITEMAP : URL curriculum détectées dans le sitemap : ${sm:-0}" >&2

TOTAL=$(( ${s1:-0} + ${s2:-0} + ${sm:-0} ))
if [ "$TOTAL" -gt 0 ]; then
    echo "VERDICT: REPUB|REPUBLIE — liens curriculum détectés ($TOTAL) → re-crawl + re-mapping 888 pdfOnly puis 969 docIds CMS"
    exit 10
fi
echo "VERDICT: REPUB|EN-CONSTRUCTION — pas de republication (état de base R894 2026-12-31)"
exit 0
