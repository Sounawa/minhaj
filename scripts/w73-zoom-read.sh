#!/bin/bash
# W73 : lectures VLM des zooms
set -e
mkdir -p /tmp/tanawi3/z-out
cd /tmp/tanawi3
read_crop () { # $1=nom $2=prompt
  [ -s "z-out/$1.txt" ] && return
  z-ai vision -p "$2" -i "z/$1.jpg" -o "z-out/raw-$1.json" >/dev/null 2>&1
  python3 -c "
import json
try:
    d=json.load(open('z-out/raw-$1.json'))
    t=d.get('answer') or d.get('choices',[{}])[0].get('message',{}).get('content') or json.dumps(d)[:200]
except Exception as e:
    t='ERR '+str(e)
open('z-out/$1.txt','w').write(t)"
  echo "$1: $(wc -c < z-out/$1.txt)"
}
P="Transcris VERBATIM tout le texte arabe visible ligne par ligne, sans traduction ni commentaire, sans reformulation. Signale chaque mot illisible par [?]. Respecte l'ordre de haut en bas et les alignements (colonnes)."
read_crop crop-203-a "$P Cette partie contient une citation de l'exégète Ibn Ashur entre guillemets suivie de questions numérotées. Transcris la citation ENTRE GUILLEMETS mot à mot, puis chaque question avec son numéro."
read_crop crop-203-b "$P Cette partie contient un tableau à deux colonnes (النعمة | كيف أحسن التعامل مع هذه النعمة). Transcris les en-têtes du tableau puis le contenu de CHAQUE ligne, colonne par colonne. Les mots isolés en caractères verticaux ou décalés sont souvent des titres répartis sur la page : transcris-les tels qu'ils apparaissent."
read_crop crop-204-a "$P Cette partie contient un tableau à trois colonnes (الآيات | القيمة | خطوات عملية). Transcris les en-têtes puis chaque ligne : le texte du verset entre crochets ۞...۞ avec son numéro de sourate/verset entre crochets [الكهف: N] EXACTEMENT tel qu'imprimé. Les autres colonnes sont souvent vides : note « vide »."
read_crop crop-204-b "$P Suite du tableau à trois colonnes. Transcris chaque ligne restante : texte du verset ۞...۞ et numéro entre crochets [الكهف: N] exactement tel qu'imprimé."
read_crop crop-205-a "$P Cette partie contient le début d'un exercice et un tableau à trois colonnes (الصورة البلاغية | الشاهد من سورة الكهف | أثرها في المعنى). Transcris le titre de l'exercice, la consigne, les en-têtes du tableau et chaque ligne de cellule remplie (versets [الكهف: N] exactement imprimés) ; note « vide » pour cellules vides."
read_crop crop-205-b "$P Cette partie contient la fin du premier tableau et un exercice numéroté 2 avec un tableau à trois colonnes (الكلمات القرآنية | الوجه القرائي | أثرها في المعنى). Transcris tout verbatim : titres, en-têtes, cellules remplies (mots exacts), « vide » pour cellules vides."
read_crop crop-208-a "$P Cette page ouvre le فهرس الأعلام (notices biographiques précédées d'un point). Pour CHAQUE notice : transcris d'abord le NOM (après le deux-points), puis toute la chaîne filiative et le reste, mot à mot. Attention particulière au troisième nom : est-il écrit « ابن الجوزي » ou « ابن الجزري » ? et au premier : « ابن أبي السعود » ?"
read_crop crop-208-b "$P Notices biographiques du فهرس الأعلام. Transcris chaque notice mot à mot : nom après les deux-points, chaîne filiative, dates de naissance et de mort en chiffres arabes (ex : سنة 150هـ). Vérifie surtout les chiffres."
read_crop crop-215-a "$P Notices bibliographiques du فهرس المصادر والمراجع (titre d'ouvrage, auteur, chaîne, taḥqīq, maison d'édition, année). Transcris chaque entrée mot à mot, surtout les chiffres des années et les noms de maisons d'édition."
read_crop crop-215-b "$P Notices bibliographiques. Transcris chaque entrée mot à mot. Attention particulière à l'entrée « التحصيل لفوائد كتاب التفصيل... » : transcris le nom de l'auteur et la maison de taḥqīq exactement ; et à l'entrée commençant par « ت... » pour Ibn al-Jawzi (est-ce « تلبيس إبليس » ?) : transcris le titre exactement."
read_crop crop-218-a "$P Notices bibliographiques. Transcris chaque entrée mot à mot, surtout chiffres et maisons d'édition."
read_crop crop-218-b "$P Notices bibliographiques. Attention : une entrée est le tafsir d'Ibn Atiyya — transcris son titre imprimé EXACTEMENT (المحرر الوجيز ?) et une autre est un commentaire du Muwaṭṭa d'al-Bājī — transcris son titre exactement (المنتقى ?). Puis toutes les entrées mot à mot."
read_crop crop-219-a "$P Notices bibliographiques. Transcris chaque entrée mot à mot, surtout chiffres et maisons d'édition."
read_crop crop-219-b "$P Dernières notices bibliographiques de la page. Attention à la dernière entrée (un manuscrit sur la lecture de Nāfiʿ par al-Jazarī) : transcris son titre exactement (النوع في مقرئ الإمام نافع ?) et note la mention finale (مخطوط ?)."
