#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur du site statique complet du Minhaj (المنهج النموذجي للتعليم العتيق).

Lit content/books/*.json (STRICTEMENT en lecture seule — la transcription
htmlFr n'est jamais modifiée) et content/manifest.json, puis produit dans
site/ un site entièrement pré-généré, sans aucun fetch à l'exécution :

  index.html                       accueil : grille des 64 livres + recherche globale
  livres/<slug>/index.html         sommaire du livre (leçons transcrites liées, autres grisées)
  livres/<slug>/introduction.html  présentation du manuel (si une intro existe)
  livres/<slug>/<docId>.html       page de leçon transcrite (htmlFr rendu tel quel)
  assets/style.css                 feuille de style unique — thème « automne »
  recherche.js                     moteur de recherche (JS pur, aucune dépendance)
  recherche/                       index de recherche découpé (titres + fragments par cycle)
  hors-ligne.html                  variante mono-fichier : tout embarqué, ouvrable en file://
  ancien-lecteur.html              copie de l'ancien lecteur SPA (chemins fetch corrigés)
  404.html, robots.txt, sitemap.xml

Publication (option --publier RACINE) : copie le contenu de site/ à la racine
RACINE du dépôt — la source GitHub Pages détectée est la branche main, chemin /.
À la racine, ancien-lecteur.html garde ses fetch « content/books/… » ; dans
site/, la copie utilise « ../../content/books/… ».

Chemins RELATIFS partout (site servi depuis /minhaj/), UTF-8, Python stdlib.
"""

import argparse
import base64
import html as html_mod
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape as xescape

# ---------------------------------------------------------------------------
# Constantes de mise en page
# ---------------------------------------------------------------------------

CSS = r"""/* ==============================================================
   Minhaj — المنهاج النموذجي للتعليم العتيق
   « Automne maghrébin — édition bibliothèque »
   Parchemin crémeux, olive profond, terracotta, or vieilli,
   motif zellige discret. CSS pur, aucune dépendance locale.
   Rangement de l'accueil par cycle scolaire (primaire → lycée).
   ============================================================== */
:root{
  --fond:#f5edda;
  --fond-2:#eddfc2;
  --carte:#fffcf3;
  --carte-2:#faf3e1;
  --encre:#2b2113;
  --encre-2:#614f38;
  --gris:#6b5d43;
  --terracotta:#a8511b;
  --terracotta-f:#8c4212;
  --or:#b98a2e;
  --or-f:#8a651c;
  --or-p:#f0dfae;
  --or-haut:#e8cf9a;
  --olive:#5b6a2c;
  --olive-f:#3c4818;
  --olive-nuit:#2c360f;
  --ligne:#d2ba8a;
  --ligne-2:#b39d68;
  --naskh:"Noto Naskh Arabic","Amiri","Scheherazade New","Geeza Pro","Traditional Arabic",serif;
  --amiri:"Amiri","Noto Naskh Arabic","Scheherazade New","Traditional Arabic",serif;
  --serif:"EB Garamond","Iowan Old Style","Palatino Linotype",Georgia,serif;
  --motif:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='84' height='84' viewBox='0 0 84 84'%3E%3Cg fill='none' stroke='%238a9a55' stroke-opacity='.16'%3E%3Cpath d='M42 9 L50 34 L75 42 L50 50 L42 75 L34 50 L9 42 L34 34 Z'/%3E%3Crect x='27' y='27' width='30' height='30' transform='rotate(45 42 42)'/%3E%3Ccircle cx='42' cy='42' r='5'/%3E%3Ccircle cx='0' cy='0' r='15'/%3E%3Ccircle cx='84' cy='0' r='15'/%3E%3Ccircle cx='0' cy='84' r='15'/%3E%3Ccircle cx='84' cy='84' r='15'/%3E%3C/g%3E%3C/svg%3E");
  --grain:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3CfeComponentTransfer%3E%3CfeFuncA type='linear' slope='.05'/%3E%3C/feComponentTransfer%3E%3C/filter%3E%3Crect width='180' height='180' filter='url(%23n)'/%3E%3C/svg%3E");
}
/* Accent par matière (automne : olives, terres, bronzes) */
[data-sujet="tawhid"]{--sujet:#4c5d1f}
[data-sujet="fiqh"]{--sujet:#7a5418}
[data-sujet="sira"]{--sujet:#9c4a12}
[data-sujet="tajwid"]{--sujet:#7d5f12}
[data-sujet="tafsir"]{--sujet:#57641d}
[data-sujet="hadith"]{--sujet:#8c4a2a}
[data-sujet="faraid"]{--sujet:#9c5c14}
[data-sujet="usul-fiqh"]{--sujet:#5c5218}
[data-sujet="mantiq"]{--sujet:#41564f}
[data-sujet="ulum-hadith"]{--sujet:#7c3f16}
[data-sujet="ulum-quran"]{--sujet:#4e6118}
[data-sujet="qiraat"]{--sujet:#8f5c18}
[data-sujet="rasm-wa-dabt"]{--sujet:#3f5b47}
[data-sujet="taqtit"]{--sujet:#6e5c20}
[data-sujet="fikr-islami"]{--sujet:#833c12}
[data-sujet="usul-qiyam"]{--sujet:#55642b}
[data-sujet="nahu"]{--sujet:#6b3a20}
[data-sujet="balagha"]{--sujet:#714a12}
[data-sujet="adab"]{--sujet:#54491a}
[data-sujet=""]{--sujet:#5c5218}

*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;color:var(--encre);
  font:18px/1.72 var(--serif);
  background:var(--fond);
  background-image:var(--grain);
}
::selection{background:var(--or-p);color:var(--encre)}
a{color:var(--terracotta-f);text-decoration:none}
a:hover{text-decoration:underline;color:var(--terracotta)}
:focus-visible{outline:3px solid var(--or);outline-offset:2px;border-radius:3px}
.hors-ecran{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
h1,h2,h3,h4{font-family:var(--serif);font-weight:600}

/* ================= en-tête ================= */
.en-tete{position:relative;background:linear-gradient(180deg,#f3e9d2,#f5edda);color:var(--encre);border-bottom:1px solid var(--ligne-2);overflow:hidden}
.en-tete::before{content:"";position:absolute;inset:0;background-image:var(--motif);opacity:.5;pointer-events:none}
.en-tete::after{content:"";display:block;height:4px;position:relative;
  repeating-linear-gradient(90deg,#d9b45c 0 18px,#a98b3a 18px 21px,#7d8c3e 21px 38px,#a98b3a 38px 41px)}
.en-tete .interieur{position:relative;max-width:1160px;margin:0 auto;padding:11px 22px;display:flex;flex-wrap:wrap;gap:2px 22px;align-items:center}
.en-tete .marque a{display:inline-flex;flex-direction:column;gap:1px}
.en-tete .marque .arabe{font-family:var(--amiri);font-size:1.55rem;line-height:1.5;color:#3c4818}
.en-tete .marque .sous-marque{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;color:#6b5d43}
.en-tete .liens{margin-inline-start:auto;display:flex;gap:8px;font-size:.85rem;flex-wrap:wrap}
.en-tete .liens a{color:#4c5d1f;border:1px solid rgba(140,120,60,.45);border-radius:99px;padding:4px 14px;background:rgba(255,252,243,.5)}
.en-tete .liens a:hover{color:#3c4818;border-color:#8a651c;text-decoration:none;background:rgba(217,180,92,.18)}

/* ================= corps ================= */
main{max-width:1160px;margin:0 auto;padding:26px 22px 44px}
main.lecture{max-width:960px}
.fil{font-size:.8rem;letter-spacing:.05em;text-transform:uppercase;color:var(--gris);margin:2px 0 20px}
.fil a{color:var(--olive-f)}
.fil .sep{margin:0 9px;color:var(--or-f)}

/* ================= héro ================= */
.heros.pleine{position:relative;background:linear-gradient(180deg,#f2e7cf,#f7f0de);color:var(--encre);
  border-bottom:1px solid var(--ligne-2);overflow:hidden;text-align:center;padding:52px 22px 46px}
.heros.pleine::before{content:"";position:absolute;inset:0;background-image:var(--motif);
  -webkit-mask-image:radial-gradient(760px 460px at 50% 0%,#000 30%,transparent 78%);
  mask-image:radial-gradient(760px 460px at 50% 0%,#000 30%,transparent 78%);pointer-events:none}
.heros.pleine::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;
  repeating-linear-gradient(90deg,#d9b45c 0 18px,#a98b3a 18px 21px,#7d8c3e 21px 38px,#a98b3a 38px 41px)}
.heros-interieur{position:relative;max-width:880px;margin:0 auto}
.heros.pleine .surline{color:#9c4a12;letter-spacing:.17em;text-transform:uppercase;font-size:.78rem;font-weight:600;margin:0}
.heros h1{margin:.3em 0 .1em}
.heros h1 .arabe{font-family:var(--amiri);font-weight:700;font-size:clamp(2.5rem,6.4vw,3.7rem);line-height:1.8;color:#3c4818;display:block}
.heros.pleine .sous{color:#614f38;max-width:700px;margin:.5em auto .2em;font-size:1.08rem;font-style:italic}
/* variante en panneau (hors-ligne, 404) */
main .heros{max-width:880px;margin:6px auto 28px;text-align:center;background:linear-gradient(180deg,#f2e7cf,#f7f0de);border-radius:18px;padding:34px 26px 30px;color:var(--encre);position:relative;overflow:hidden;border:1px solid var(--ligne-2)}
main .heros::before{content:"";position:absolute;inset:0;background-image:var(--motif);opacity:.6;pointer-events:none}
main .heros .surline{color:#9c4a12;letter-spacing:.15em;text-transform:uppercase;font-size:.78rem;font-weight:600;margin:0;position:relative}
main .heros h1{position:relative}
main .heros h1 .arabe{font-family:var(--amiri);font-weight:700;font-size:2.25rem;line-height:1.85;color:#3c4818;display:block}
main .heros .sous{color:#614f38;max-width:680px;margin:.45em auto .2em;position:relative}

/* ornement : filets + trois losanges */
.ornement{display:flex;align-items:center;gap:9px;max-width:420px;margin:18px auto 6px;position:relative}
.ornement span{flex:1;height:1px;background:linear-gradient(90deg,transparent,#b98a2e)}
.ornement span:last-child{background:linear-gradient(90deg,#b98a2e,transparent)}
.ornement i{width:5px;height:5px;background:#d9b45c;transform:rotate(45deg);flex:none}
.ornement i:first-of-type{width:7px;height:7px}

/* statistiques */
.stats{display:flex;max-width:660px;margin:26px auto 4px;border:1px solid rgba(160,130,60,.45);border-radius:16px;background:rgba(255,253,246,.72);overflow:hidden;position:relative}
.stat{flex:1;padding:15px 8px 12px;border-inline-end:1px solid rgba(160,130,60,.28)}
.stat:last-child{border-inline-end:0}
.stat b{display:block;font-size:1.7rem;line-height:1.15;color:#7a5418;font-variant-numeric:tabular-nums;font-weight:700}
.stat span{font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;color:#6b5d43}
/* variante claire (hors-ligne/404 en panneau sombre -> mêmes tons) */
main .heros .stats{border-color:rgba(160,130,60,.45);background:rgba(255,253,246,.72)}

/* progression */
.prog{max-width:560px;margin:20px auto 0;position:relative}
.barre{height:9px;background:rgba(120,90,30,.14);border:1px solid rgba(160,130,60,.4);border-radius:99px;overflow:hidden}
.barre span{display:block;height:100%;background:linear-gradient(90deg,#8a651c,#d9b45c 60%,#e8cf9a);border-radius:99px}
.compte{font-size:.94rem;color:#6b5d43;margin:10px 0 0}
.compte strong{color:#3c4818;font-size:1.1rem}
main .heros .prog{margin-top:18px}

/* ================= recherche ================= */
.recherche{position:relative;max-width:680px;margin:28px auto 6px}
.recherche input{width:100%;font:17px/1.4 var(--serif);padding:14px 20px 14px 48px;border:1px solid rgba(201,185,141,.9);border-radius:14px;background:var(--carte);color:var(--encre);box-shadow:0 6px 16px -10px rgba(120,90,30,.35),0 2px 6px -3px rgba(120,90,30,.2)}
.recherche input::placeholder{color:#8b7c5e;font-style:italic}
.recherche input:focus{border-color:#d9b45c;outline:2px solid rgba(217,180,92,.4)}
.recherche input{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Ccircle cx='8.5' cy='8.5' r='5.5' fill='none' stroke='%238a651c' stroke-width='2'/%3E%3Cline x1='13' y1='13' x2='18' y2='18' stroke='%238a651c' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:16px 50%;background-size:19px}
.statut{color:#6e6046;font-size:.85rem;margin:8px 4px}
.resultats{margin-top:12px;text-align:start}
.resultats ol{list-style:none;margin:8px 0 0;padding:0}
.resultats li{background:var(--carte);border:1px solid var(--ligne);border-radius:12px;padding:13px 17px;margin-bottom:9px;box-shadow:0 4px 14px -8px rgba(70,50,15,.35);color:var(--encre)}
.resultats li.r-livre{border-inline-start:4px solid var(--olive)}
.resultats li.r-lecon{border-inline-start:4px solid var(--or)}
.resultats .r-titre{font-weight:700}
.resultats .r-titre a{display:inline}
.resultats .r-livre-n{color:var(--gris);font-size:.8rem;margin-inline-start:9px;letter-spacing:.04em}
.resultats .r-extrait{margin:7px 0 0;font-size:.94rem;color:var(--encre-2);line-height:2.05}
.resultats .r-extrait mark{background:var(--or-p);color:var(--encre);padding:0 3px;border-radius:3px}
.resultats .r-compte{color:#6e6046;font-size:.88rem;margin:12px 4px}
main .heros .resultats .r-compte{color:#6e6046}

/* ================= navigation par cycle ================= */
.cycle-nav{position:sticky;top:0;z-index:50;background:rgba(245,237,218,.94);backdrop-filter:blur(9px);border-bottom:1px solid var(--ligne-2);box-shadow:0 6px 18px -14px rgba(70,50,15,.5)}
.cycle-nav .interieur{max-width:1160px;margin:0 auto;padding:10px 22px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap;align-items:center}
.cycle-nav .nav-titre{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--gris);margin-inline-end:6px}
.cycle-nav a{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--ligne-2);border-radius:99px;padding:6px 16px;font-size:.9rem;color:var(--encre-2);background:var(--carte);transition:border-color .15s ease,background .15s ease,color .15s ease,box-shadow .15s ease}
.cycle-nav a i{width:9px;height:9px;border-radius:3px;background:var(--nav-coul,#5c5218);flex:none;transform:rotate(45deg)}
.cycle-nav a:hover{text-decoration:none;border-color:var(--nav-coul,#8a651c);color:var(--nav-coul-f,#3c4818);background:var(--carte-2)}
.cycle-nav a b.nav-n{flex:none;font:700 .78rem/1 var(--serif);font-variant-numeric:tabular-nums;color:var(--nav-coul-f,#5c5218);background:rgba(90,70,30,.09);border-radius:99px;padding:2.5px 8px;margin-inline-start:1px}
.cycle-nav a[data-ouvert]{background:var(--nav-coul,#5c5218);border-color:var(--nav-coul-f,#37430f);color:#f6efdb;box-shadow:0 6px 14px -7px rgba(50,32,8,.6)}
.cycle-nav a[data-ouvert] i{background:#f6efdb}
.cycle-nav a[data-ouvert] b.nav-n{color:#f6efdb;background:rgba(0,0,0,.26)}
.nav-tout{cursor:pointer;font-family:var(--serif);font-size:.85rem;letter-spacing:.02em;color:var(--encre-2);background:transparent;border:1px dashed var(--ligne-2);border-radius:99px;padding:6px 15px;transition:border-color .15s ease,color .15s ease}
.nav-tout:hover{border-color:var(--or);color:var(--or-f);border-style:solid}
.nav-tout[aria-pressed="true"]{color:var(--terracotta-f);border-color:var(--terracotta);border-style:solid}

/* ================= cycles (bibliothèque par niveau) ================= */
/* Chaque cycle est un onglet rétractable : élément details.cycle */
details.cycle{margin:36px 0 10px;scroll-margin-top:60px}
.cycle{scroll-margin-top:60px}
.cycle-tete{position:relative;display:flex;align-items:center;gap:18px;flex-wrap:wrap;
  border-radius:18px;padding:20px 26px;color:var(--encre);overflow:hidden;border:1px solid var(--ligne-2);border-inline-start:6px solid var(--cycle,#7a5418);
  background:linear-gradient(122deg,var(--cycle-voile,#f3ead8),var(--carte-2) 88%);
  box-shadow:0 14px 30px -24px rgba(70,50,15,.45)}
details.cycle>summary.cycle-tete{cursor:pointer;list-style:none;-webkit-user-select:none;user-select:none;transition:filter .15s ease,box-shadow .15s ease}
details.cycle>summary.cycle-tete::-webkit-details-marker{display:none}
details.cycle>summary.cycle-tete::marker{content:""}
details.cycle>summary.cycle-tete:hover{filter:none;background:linear-gradient(122deg,var(--cycle-voile,#f3ead8),var(--carte) 88%);box-shadow:0 18px 36px -24px rgba(70,50,15,.55)}
details.cycle[open]>summary.cycle-tete{border-radius:18px 18px 0 0;box-shadow:none}
details.cycle[open]>summary.cycle-tete:hover{filter:brightness(1.04)}
.cycle-chev{position:relative;flex:none;width:38px;height:38px;margin-inline-start:2px;border-radius:50%;
  border:1.5px solid var(--ligne-2);background:var(--carte);display:grid;place-items:center;color:var(--encre-2);
  transition:transform .24s ease,background .15s ease}
details.cycle>summary.cycle-tete:hover .cycle-chev{background:var(--fond-2);border-color:var(--or)}
details.cycle[open] .cycle-chev{transform:rotate(180deg)}
.cycle-corps{border:1px solid var(--ligne-2);border-top:0;border-radius:0 0 18px 18px;
  background:rgba(255,252,243,.5);padding:4px 20px 12px}
details.cycle[open] .cycle-corps{animation:cycle-apparait .28s ease}
@keyframes cycle-apparait{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
  details.cycle[open] .cycle-corps{animation:none}
  html{scroll-behavior:auto}
}
.cycle-tete::before{content:"";position:absolute;inset:0;background-image:var(--motif);opacity:.4;pointer-events:none}
.cycle-medaille{position:relative;flex:none;width:54px;height:54px;border-radius:50%;border:2px solid var(--cycle-nuit,#4a3210);
  background:var(--cycle,#7a5418);display:grid;place-items:center;font:700 1.5rem/1 var(--serif);color:#fff;
  box-shadow:inset 0 0 0 3px rgba(255,255,255,.18)}
.cycle-titres{position:relative;flex:1;min-width:230px}
.cycle-titres h2{margin:0;font-size:1.42rem;line-height:1.35;font-weight:600;letter-spacing:.01em;color:#2b2113}
.cycle-titres .cycle-meta{margin:3px 0 0;font-size:.86rem;color:#6b5d43;letter-spacing:.03em}
.cycle-ar{position:relative;font-family:var(--amiri);font-size:1.85rem;line-height:1.7;color:var(--cycle-nuit,var(--encre));white-space:nowrap}
.cycle-compte{position:relative;flex:none;font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;color:var(--cycle-nuit,#4a3210);border:1px solid var(--ligne-2);border-radius:99px;padding:6px 14px;background:rgba(255,252,243,.75);white-space:nowrap}

/* sous-onglet d'un niveau — details.niveau imbriqué dans le cycle.
   Refermé par défaut : un niveau = une ligne compacte (badge, libellés,
   effectif, chevron). Les couleurs héritent des variables posées sur
   l'élément parent details.cycle (style_cycle()). */
details.niveau{margin:16px 0;border:1px solid var(--ligne-2);border-radius:14px;background:var(--carte);overflow:hidden;scroll-margin-top:64px}
details.niveau[open]{background:rgba(255,252,243,.6);box-shadow:0 12px 28px -22px rgba(70,50,15,.55)}
details.niveau>summary.niveau-tete{cursor:pointer;list-style:none;-webkit-user-select:none;user-select:none;display:flex;align-items:center;gap:13px;padding:12px 16px;transition:background .15s ease}
details.niveau>summary.niveau-tete::-webkit-details-marker{display:none}
details.niveau>summary.niveau-tete::marker{content:""}
details.niveau>summary.niveau-tete:hover{background:var(--carte-2)}
details.niveau[open]>summary.niveau-tete{border-bottom:1px dashed var(--ligne-2)}
.niveau-filet{flex:1;min-width:14px;height:1px;background:linear-gradient(90deg,var(--ligne-2),transparent)}
.niveau-badge{flex:none;min-width:50px;height:50px;padding:0 8px;border-radius:13px;display:grid;place-items:center;
  background:linear-gradient(150deg,var(--cycle,#7a5418),var(--cycle-nuit,#4a3210));color:#f6efdb;
  font:700 1.22rem/1 var(--serif);font-variant-numeric:tabular-nums;letter-spacing:.02em;
  box-shadow:0 6px 14px -7px rgba(50,32,8,.7),inset 0 1px 0 rgba(255,255,255,.22)}
.niveau-lib{display:flex;flex-direction:column;gap:0;min-width:0}
.niveau-lib .niveau-fr{font-size:1.1rem;font-weight:600;color:var(--encre);letter-spacing:.01em;line-height:1.3}
.niveau-lib .niveau-ar{font-family:var(--amiri);font-size:1.32rem;line-height:1.9;color:var(--encre-2)}
.niveau-n{flex:none;font-size:.75rem;letter-spacing:.09em;text-transform:uppercase;color:var(--encre-2);
  border:1px solid var(--ligne-2);border-radius:99px;padding:4px 12px;background:var(--carte-2);white-space:nowrap}
.niveau-chev{flex:none;width:29px;height:29px;border-radius:50%;border:1.5px solid var(--ligne-2);background:var(--carte-2);
  display:grid;place-items:center;color:var(--encre-2);transition:transform .22s ease,background .15s ease,color .15s ease,border-color .15s ease}
details.niveau>summary.niveau-tete:hover .niveau-chev{background:var(--fond-2);border-color:var(--or);color:var(--or-f)}
details.niveau[open] .niveau-chev{transform:rotate(180deg)}
.niveau-corps{padding:6px 14px 16px}
details.niveau[open] .niveau-corps{animation:cycle-apparait .26s ease}
@media (prefers-reduced-motion:reduce){
  details.niveau[open] .niveau-corps{animation:none}
}

/* ================= grille et cartes des livres ================= */
.grille{display:grid;grid-template-columns:repeat(auto-fill,minmax(252px,1fr));gap:15px}
.carte-cadre{display:contents}
.carte{--sujet:#5c5218;position:relative;display:flex;flex-direction:column;background:var(--carte);
  border:1px solid var(--ligne);border-inline-start:4px solid var(--sujet);border-radius:13px;padding:16px 16px 13px;
  color:inherit;overflow:hidden;transition:transform .16s ease,box-shadow .16s ease,border-color .16s ease}
.carte::before{content:"";position:absolute;top:0;inset-inline:0;height:56px;background:linear-gradient(180deg,rgba(185,138,46,.075),transparent);pointer-events:none}
.carte::after{content:"";position:absolute;top:9px;inset-inline-end:9px;width:20px;height:20px;border-top:1px solid rgba(185,138,46,.4);border-inline-end:1px solid rgba(185,138,46,.4);border-start-end-radius:7px}
.carte:hover{text-decoration:none;transform:translateY(-3px);box-shadow:0 16px 30px -16px rgba(70,50,15,.5);border-color:var(--ligne-2);border-inline-start-color:var(--sujet);color:inherit}
.puces{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px;position:relative}
.chip{font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:#614f38;border:1px solid rgba(160,130,60,.28);border-radius:99px;padding:2.5px 11px;background:var(--fond-2);white-space:nowrap}
.chip-sujet{color:var(--sujet,#5c5218);border-color:var(--sujet,#c9b98d);background:rgba(255,252,243,.6)}
.chip-lien{cursor:pointer;font-size:.75rem;padding:5px 14px}
a.chip-lien:hover{text-decoration:none;border-color:var(--or);color:var(--or-f)}
.carte .t-ar{font-family:var(--amiri);font-size:1.5rem;line-height:2.1;text-align:center;display:block;margin:1px 0 7px;color:#35420f;position:relative}
.carte .t-fr{display:block;text-align:center;font-size:.92rem;line-height:1.55;color:var(--encre-2);flex:1;position:relative}
.carte-pied{margin-top:13px;padding-top:11px;border-top:1px dashed var(--ligne-2);display:flex;flex-direction:column;gap:8px;position:relative}
.carte .compte{font-size:.83rem;color:var(--gris);margin:0}
.mini-barre{height:5px;border-radius:99px;background:var(--fond-2);overflow:hidden;display:block}
.mini-barre span{display:block;height:100%;background:linear-gradient(90deg,var(--olive-f),#7d8c3e);border-radius:99px}
.carte.a-faire .t-ar{color:#a39472}
.carte.a-faire{border-inline-start-color:#b3a27e}
.carte.a-faire .mini-barre span{background:#b3a27e}

/* ================= sommaire d’un livre ================= */
.livre-tete{max-width:800px;margin:4px auto 28px;text-align:center;background:var(--carte);border:1px solid var(--ligne-2);border-radius:18px;padding:32px 28px 26px;position:relative;box-shadow:0 6px 22px -14px rgba(90,70,30,.45);overflow:hidden}
.livre-tete::before{content:"";position:absolute;inset:8px;border:1px solid rgba(185,138,46,.4);border-radius:12px;pointer-events:none}
.livre-tete::after{content:"";position:absolute;top:0;inset-inline:0;height:5px;background:var(--sujet,#5c5218)}
.livre-tete .puces{justify-content:center;margin:2px 0 14px;position:relative}
.livre-tete h1{margin:.05em 0 .05em;position:relative}
.livre-tete h1 .arabe{font-family:var(--amiri);font-weight:700;font-size:2.25rem;line-height:1.9;color:#35420f;display:block}
.livre-tete .t-fr{color:var(--encre-2);margin:.1em 0 0;font-size:1.02rem;position:relative}
.livre-tete .prog{margin-top:18px}
.livre-tete .barre{background:var(--fond-2);border-color:var(--ligne-2)}
.livre-tete .barre span{background:linear-gradient(90deg,var(--olive-f),#7d8c3e)}
.livre-tete .compte{color:var(--encre-2)}
.livre-tete .compte strong{color:var(--encre)}

/* liste des leçons */
.lecons{list-style:none;margin:0 auto 36px;max-width:800px;padding:0;border:1px solid var(--ligne);border-radius:15px;background:var(--carte);overflow:hidden;box-shadow:0 6px 22px -16px rgba(90,70,30,.45)}
.lecons li{border-bottom:1px solid var(--ligne)}
.lecons li:last-child{border-bottom:0}
.lecons li a,.lecons .ligne-lecon{display:flex;gap:15px;align-items:flex-start;padding:13px 20px}
.lecons li a:hover{background:var(--carte-2);text-decoration:none}
.badge{flex:none;min-width:34px;height:34px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:var(--fond-2);border:1px solid var(--ligne-2);color:var(--encre-2);font-size:.84rem;font-variant-numeric:tabular-nums;font-weight:700;margin-top:3px}
.lecons .fait .badge{background:linear-gradient(150deg,var(--olive),var(--olive-f));border-color:var(--olive-f);color:#f6f2df}
.lecons .intro-l .badge{background:linear-gradient(150deg,#c39a3b,#8a651c);border-color:#8a651c;color:#fffdf6;font-size:.85rem}
.libelles{display:flex;flex-direction:column;gap:1px;min-width:0;flex:1}
.lecons .t-ar{font-family:var(--amiri);font-size:1.3rem;line-height:2.05;color:var(--encre)}
.lecons .t-fr{color:var(--encre-2);font-size:.9rem;line-height:1.55}
.lecons li.a-faire{background:repeating-linear-gradient(45deg,transparent 0 13px,rgba(160,130,60,.06) 13px 26px)}
.lecons li.a-faire .t-ar,.lecons li.a-faire .t-fr{color:var(--gris)}
.lecons .pdf{flex:none;align-self:center;font-size:.78rem;letter-spacing:.04em;color:var(--or-f);border:1px solid var(--ligne-2);border-radius:99px;padding:3px 12px}
.lecons .pdf:hover{border-color:var(--or);text-decoration:none}

/* ================= page de leçon ================= */
.contenu{max-width:860px;margin:0 auto;background:#fffdf6;border:1px solid #d5c395;border-radius:8px;padding:46px 56px 42px;position:relative;box-shadow:0 22px 44px -28px rgba(70,50,15,.55)}
.contenu::before{content:"";position:absolute;inset:9px;border:1px solid rgba(185,138,46,.35);border-radius:4px;pointer-events:none}
.contenu::after{content:"";position:absolute;top:-10px;left:50%;transform:translateX(-50%) rotate(45deg);width:14px;height:14px;background:var(--or);border:2.5px solid var(--fond)}
.contenu h1{font-size:1.7rem;line-height:1.65;color:#35420f;text-align:center;margin:.1em 0 .9em;padding-bottom:.6em;border-bottom:1px solid var(--ligne-2);position:relative}
.contenu h1::after{content:"";position:absolute;bottom:-5px;left:50%;transform:translateX(-50%) rotate(45deg);width:9px;height:9px;background:var(--or)}
.contenu h2{font-size:1.32rem;line-height:1.6;color:#35420f;margin:2em 0 .7em;padding:0 0 .35em;padding-inline-start:26px;border-bottom:1px solid var(--ligne);position:relative}
.contenu h2::before{content:"";position:absolute;inset-inline-start:2px;top:.52em;width:9px;height:9px;background:var(--or);transform:rotate(45deg)}
.contenu h3{font-size:1.12rem;line-height:1.6;color:var(--terracotta-f);margin:1.6em 0 .45em}
.contenu h4,.contenu h5,.contenu h6{font-size:1rem;color:var(--encre-2);margin:1.3em 0 .4em}
.contenu p{margin:1em 0;line-height:1.9}
.contenu em{font-style:italic;color:#6d4318}
.contenu strong{color:var(--encre)}
.contenu ul{list-style:none;margin:.9em 0;padding:0}
.contenu ul li{margin:.45em 0;padding-inline-start:19px;position:relative}
.contenu ul li::before{content:"";position:absolute;inset-inline-start:3px;top:.72em;width:6px;height:6px;background:var(--or);transform:rotate(45deg);opacity:.85}
.contenu ol{margin:.9em 0;padding-inline-start:26px}
.contenu ol li{margin:.45em 0}
.contenu ol li::marker{color:var(--terracotta-f);font-weight:700}
.contenu dl{margin:.9em 0}
.contenu dt{font-weight:700;margin-top:.75em;color:#35420f}
.contenu dd{margin:.15em 0 .15em 1.4em}
.contenu blockquote{border-inline-start:3px solid var(--or);margin:1.1em 0;padding:.2em 0 .2em 1.15em;color:var(--encre-2);font-style:italic}
.contenu table{border-collapse:collapse;margin:1.2em 0;width:100%;font-size:.95em;line-height:1.7;background:var(--carte-2)}
.contenu th,.contenu td{border:1px solid var(--ligne-2);padding:8px 13px;vertical-align:top}
.contenu th{background:var(--or-p);color:var(--encre);font-weight:700}
.contenu sup{font-size:.72em}
.contenu code{font-size:.9em;background:var(--carte-2);border:1px solid var(--ligne);border-radius:4px;padding:0 5px}
.contenu [lang="ar"]{font-family:var(--naskh);font-size:1.5em;line-height:2.35;color:#22300b}
.contenu .intro-arabe{direction:rtl;text-align:right;border:1px solid var(--ligne);border-inline-start:4px solid var(--or);border-radius:10px;background:var(--carte-2);padding:20px 24px;margin:1.3em 0}
.contenu .intro-arabe [lang="ar"]{font-size:1.42em}

/* ================= navigation précédent / suivant ================= */
.pn{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;align-items:stretch;max-width:860px;margin:26px auto 0}
.pn a,.pn .pn-vide{background:var(--carte);border:1px solid var(--ligne);border-radius:12px;padding:12px 16px;font-size:.94rem;line-height:1.6;color:var(--olive-f)}
.pn a:hover{text-decoration:none;border-color:var(--or);box-shadow:0 8px 18px -12px rgba(120,90,30,.6)}
.pn .pn-l{display:block;font-size:.78rem;letter-spacing:.11em;text-transform:uppercase;color:var(--gris);margin-bottom:3px}
.pn .pn-suiv{text-align:end}
.pn .pn-sommaire{background:linear-gradient(150deg,var(--olive),var(--olive-f));border-color:var(--olive-f);color:#f2ecd9;text-align:center;padding:12px 20px;font-size:.9rem}
.pn .pn-sommaire:hover{filter:brightness(1.08)}
.pn .pn-vide{color:var(--gris);border-style:dashed;background:transparent}

/* ================= hors-ligne : accordéons ================= */
details.lecon{background:var(--carte);border:1px solid var(--ligne);border-radius:12px;margin:10px 0;overflow:hidden}
details.lecon summary{cursor:pointer;padding:13px 20px;display:flex;gap:15px;align-items:flex-start;list-style:none}
details.lecon summary::-webkit-details-marker{display:none}
details.lecon summary::before{content:"";flex:none;width:9px;height:9px;background:var(--or);transform:rotate(45deg);margin-top:15px;transition:transform .15s ease}
details.lecon[open] summary::before{transform:rotate(225deg)}
details.lecon[open] summary{border-bottom:1px dashed var(--ligne-2);background:var(--carte-2)}
details.lecon summary:hover{background:var(--carte-2)}
details.lecon .contenu{background:none;border:none;border-radius:0;padding:18px 26px 22px;margin:0;max-width:none;box-shadow:none}
details.lecon .contenu::before,details.lecon .contenu::after{display:none}
.section-livre{margin:34px 0}
.section-livre>h2{font-size:1.2rem;font-weight:600;color:#35420f;border-bottom:2px solid var(--ligne-2);padding-bottom:.35em;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.section-livre>h2 .arabe{font-family:var(--amiri);font-size:1.75rem}
.section-livre .meta-l{font-size:.83rem;color:var(--gris);margin:.25em 0 12px}

/* titres de parties (hors-ligne) */
.hors-ligne-partie{display:flex;align-items:center;gap:14px;margin:44px 2px 18px;font-size:1.3rem;font-weight:600;color:#35420f}
.hors-ligne-partie::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--ligne-2),transparent)}
.hors-ligne-partie::before{content:"";width:10px;height:10px;background:var(--or);transform:rotate(45deg);flex:none}

/* ================= bandeau (404, ancien lecteur) ================= */
.bandeau{background:#f2e7cf;border-bottom:3px solid var(--or);color:#5c5218;text-align:center;font-size:.88rem;padding:10px 16px}
.bandeau a{color:#9c4a12;font-weight:700;text-decoration:underline}

/* ================= pied de page ================= */
.pied{position:relative;background:linear-gradient(180deg,#f3e9d2,#efe4c9);color:#6b5d43;border-top:1px solid var(--ligne-2);margin-top:48px;overflow:hidden}
.pied::before{content:"";position:absolute;inset:0;background-image:var(--motif);opacity:.35;pointer-events:none}
.pied::after{content:"";position:relative;display:block;height:4px;
  repeating-linear-gradient(90deg,#d9b45c 0 18px,#a98b3a 18px 21px,#7d8c3e 21px 38px,#a98b3a 36px 39px)}
.pied .interieur{position:relative;max-width:1160px;margin:0 auto;padding:28px 22px 32px;text-align:center;font-size:.86rem;line-height:2}
.pied-orn{display:flex;align-items:center;justify-content:center;gap:8px;margin:0 0 12px}
.pied-orn i{width:5px;height:5px;background:var(--or);transform:rotate(45deg)}
.pied-orn i:first-child{width:7px;height:7px}
.pied-orn span{width:60px;height:1px;background:linear-gradient(90deg,transparent,#a98b3a)}
.pied-orn span:last-child{background:linear-gradient(90deg,#a98b3a,transparent)}
.pied a{color:#9c4a12}
.pied .pied-liens span{margin:0 8px;color:#8b7c5e}

/* ================= statut de traduction (savante / auto) — R715 ================= */
.puce-trad{flex:none;align-self:center;font-size:.75rem;letter-spacing:.06em;text-transform:uppercase;font-weight:700;border-radius:99px;padding:3px 12px;border:1px solid var(--ligne-2);white-space:nowrap}
.puce-trad.sav{color:#3c4818;border-color:#8a9a55;background:#eef0d6}
.puce-trad.auto{color:var(--gris);background:var(--carte-2);font-weight:600}
.trad-etat{margin:-10px 0 20px;text-align:center}
.trad-etat .puce-trad{display:inline-block}
.barre-savante span{background:linear-gradient(90deg,#8a651c,#d9b45c)}
.prog-savante{margin-top:10px}

/* section « traduction savante » de l'accueil */
.zone-savante{max-width:1160px;margin:30px auto 0;padding:0 22px}
.savante-note{font-size:.94rem;line-height:1.8;color:var(--encre-2);background:var(--carte-2);border:1px dashed var(--ligne-2);border-radius:10px;padding:12px 16px;margin:14px 2px}
.savante-note strong{color:var(--encre)}
.savante-liste{list-style:none;margin:0 0 8px;padding:0}
.savante-liste li{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;background:var(--carte);border:1px solid var(--ligne);border-radius:12px;padding:10px 16px;margin:8px 0}
.savante-liste li.ok-total{border-inline-start:4px solid var(--olive)}
.savante-liste li.partiel{border-inline-start:4px solid var(--or)}
.savante-liste li.vide{border-inline-start:4px solid #b3a27e}
.sav-livre{font-weight:600;color:var(--encre);flex:0 1 auto}
.sav-livre:hover{color:var(--terracotta-f)}
.sav-ar{font-family:var(--amiri);color:#35420f;font-size:1.02rem;line-height:1.9}
.savante-liste .barre-sav{flex:1 1 110px;min-width:90px;height:6px;background:var(--fond-2);border-radius:99px;overflow:hidden;display:block}
.barre-sav span{display:block;height:100%;background:linear-gradient(90deg,#8a651c,#d9b45c);border-radius:99px}
.sav-chips{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.chip-sav{font-size:.75rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#3c4818;border:1px solid #8a9a55;border-radius:99px;padding:2.5px 11px;background:#eef0d6;white-space:nowrap}
.chip-att{font-size:.75rem;font-weight:600;letter-spacing:.04em;color:var(--terracotta-f);border:1px dashed var(--terracotta);border-radius:99px;padding:2.5px 11px;background:var(--carte-2);white-space:nowrap}
.chip-tr{font-size:.75rem;font-weight:600;letter-spacing:.04em;color:var(--gris);border:1px solid var(--ligne-2);border-radius:99px;padding:2.5px 11px;background:var(--carte-2);white-space:nowrap}
.puce-vide{color:var(--gris);border-style:dashed;background:transparent}

/* ================= impression ================= */
@media print{
  .en-tete,.pied,.fil,.pn,.recherche,.bandeau,.stats,.cycle-nav{display:none}
  .contenu{border:0;box-shadow:none;padding:0}
  .contenu::before,.contenu::after{display:none}
  body{background:#fff}
}

/* ================= écrans étroits ================= */
@media (max-width:760px){
  body{font-size:16.5px}
  .en-tete .interieur{padding:10px 16px;gap:2px 14px}
  .en-tete .marque .arabe{font-size:1.3rem}
  .en-tete .liens{margin-inline-start:0;gap:8px}
  main{padding:22px 14px 36px}
  .heros.pleine{padding:38px 16px 34px}
  .contenu{padding:28px 20px 26px}
  .lecons li a,.lecons .ligne-lecon{padding:12px 14px;gap:11px}
  .details-lecon-gap{display:none}
  .pn{grid-template-columns:1fr}
  .pn .pn-sommaire{order:-1}
  .stats{flex-direction:column}
  .stat{border-inline-end:0;border-bottom:1px solid rgba(160,130,60,.28);padding:11px 8px 9px}
  .stat:last-child{border-bottom:0}
  .cycle-nav{top:0}
  .cycle-nav .interieur{padding:8px 12px;gap:7px}
  .cycle-nav .nav-titre{display:none}
  .cycle-nav a{padding:5px 13px;font-size:.85rem}
  /* la barre d'onglets passe sur deux rangées : marges d'ancre plus grandes */
  details.cycle,.cycle{scroll-margin-top:104px}
  details.niveau{scroll-margin-top:150px}
  details.cycle{margin:28px 0 8px}
  .cycle-tete{padding:16px 16px;gap:12px;border-radius:15px}
  .cycle-chev{width:31px;height:31px}
  .cycle-chev svg{width:16px;height:16px}
  .cycle-corps{padding:2px 10px 8px;border-radius:0 0 15px 15px}
  .nav-tout{padding:5px 12px;font-size:.8rem}
  .cycle-nav a b.nav-n{font-size:.75rem;padding:2px 7px}
  .cycle-medaille{width:44px;height:44px;font-size:1.25rem}
  .cycle-titres h2{font-size:1.18rem}
  .cycle-titres .cycle-meta{font-size:.78rem}
  .cycle-ar{font-size:1.45rem}
  .cycle-compte{font-size:.75rem;padding:4px 11px}
  details.niveau{margin:13px 0}
  details.niveau>summary.niveau-tete{gap:10px;padding:10px 12px}
  .niveau-badge{min-width:42px;height:42px;font-size:1.02rem;border-radius:11px}
  .niveau-lib .niveau-ar{font-size:1.12rem}
  .niveau-lib .niveau-fr{font-size:.98rem}
  .niveau-n{font-size:.75rem;padding:3px 10px}
  .niveau-chev{width:25px;height:25px}
  .niveau-corps{padding:4px 8px 12px}
  .grille{grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:11px}
  .carte{padding:13px 12px 11px;border-inline-start-width:3px}
  .carte .t-ar{font-size:1.24rem;line-height:2}
  .carte .t-fr{font-size:.84rem}
  .livre-tete{padding:24px 16px 20px}
  .livre-tete h1 .arabe{font-size:1.7rem}
  .contenu h1{font-size:1.4rem}
  .zone-savante{padding:0 14px;margin-top:22px}
  .savante-liste li{flex-direction:column;align-items:flex-start;gap:5px;padding:9px 12px}
  .savante-liste .barre-sav{flex:none;width:100%;min-width:0;height:6px}
  .trad-etat{margin-top:-6px}
}
@media (max-width:420px){
  .grille{grid-template-columns:1fr}
  .cycle-compte{display:none}
  .cycle-ar{display:none}
}
/* ---- Commentaires pédagogiques (mission « leçon + commentaire ») ---- */
.puce-comm{flex:none;align-self:center;font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;font-weight:700;border-radius:99px;padding:3px 11px;border:1px solid var(--olive);color:var(--olive-f);background:#edf0da;white-space:nowrap}
.commentaire{margin:30px 0 6px;padding:26px 30px;border:1px solid var(--ligne-2);border-inline-start:4px solid var(--olive);border-radius:14px;background:var(--carte)}
.commentaire h2{font-size:1.22rem;font-weight:700;color:var(--olive-f);display:flex;align-items:center;gap:10px;margin:0 0 8px;flex-wrap:wrap}
.commentaire h2 .comm-ar{font-family:var(--amiri);font-size:1.4rem;font-weight:700;line-height:1.6}
.comm-med{color:var(--olive);flex:none}
.comm-resume{font-weight:600;color:var(--encre-2)}
.comm-explication p{margin:.55em 0}
.commentaire h3{font-size:1.04rem;color:var(--olive-f);margin:1.15em 0 .4em}
.comm-points li{margin:.32em 0}
.comm-vocab{width:100%;border-collapse:collapse;margin-top:.45em}
.comm-vocab td{border-top:1px solid var(--ligne-2);padding:7px 10px;vertical-align:top}
.comm-vocab tr:first-child td{border-top:0}
.comm-v-ar{font-family:var(--amiri);font-size:1.22rem;line-height:1.8;white-space:nowrap}
.comm-v-tr{font-style:italic;color:var(--encre-2);width:30%}
.comm-avert{margin-top:1em;padding:10px 14px;border-radius:10px;background:var(--fond-2);color:var(--encre-2)}
.comm-meta{margin:16px 0 0;font-size:.78rem;color:var(--gris)}
.comm-compte-livre{color:var(--olive-f)}
/* zone d'avancement sur l'accueil */
.zone-commentaires{max-width:1160px;margin:30px auto 0;padding:0 22px}
.comm-liste{list-style:none;margin:14px 0 0;padding:0}
.comm-liste li{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;padding:10px 4px;border-top:1px solid var(--ligne-2)}
.comm-livre{font-weight:600;color:var(--encre);text-decoration:none}
.comm-livre:hover{color:var(--olive-f);text-decoration:underline}
.comm-livre-ar{font-family:var(--amiri);font-size:1.12rem;line-height:1.7;color:var(--encre-2)}
.chip-comm{flex:none;border-radius:99px;border:1px solid var(--olive);color:var(--olive-f);background:#edf0da;font-size:.78rem;font-weight:600;padding:3px 12px;white-space:nowrap}
@media (max-width:710px){
  .zone-commentaires{padding:0 14px;margin-top:22px}
  .commentaire{padding:20px 18px}
  .comm-v-tr{width:auto}
}

/* ============================================================
   Page « Avancement » — documents faits / restants (R721)
   ============================================================ */
.lien-av-line{margin-top:16px;position:relative}
.heros a.lien-av{color:#9c4a12;font-size:.95rem;text-decoration:none;border-bottom:1px dotted rgba(156,74,18,.55);padding-bottom:1px}
.heros a.lien-av:hover,.heros a.lien-av:focus-visible{color:#7a3a0d;border-bottom-color:#7a3a0d}
.av-bloc{max-width:1120px;margin:30px auto;padding:0 18px}
.av-bloc h2{font-size:1.35rem;color:var(--encre);margin:0 0 12px}
.av-note{font-size:.92rem;color:var(--encre-2);margin:0 0 14px;max-width:920px;line-height:1.65}
.av-table-wrap{overflow-x:auto;border-radius:14px;border:1px solid var(--ligne);background:var(--carte);box-shadow:0 10px 28px -22px rgba(70,50,15,.6)}
.av-table{border-collapse:collapse;width:100%;min-width:840px;font-size:.93rem}
.av-table th{background:var(--fond-2);color:var(--encre-2);text-align:left;font-size:.78rem;letter-spacing:.07em;text-transform:uppercase;padding:11px 12px;border-bottom:2px solid var(--ligne-2);white-space:nowrap}
.av-table th:nth-child(n+3),.av-table td:nth-child(n+3){text-align:right}
.av-table td{padding:10px 12px;border-top:1px solid var(--ligne);vertical-align:middle}
.av-table tbody tr:first-child td{border-top:0}
.av-table tbody tr:hover td{background:rgba(240,223,174,.28)}
.av-table td.n{font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--encre)}
.av-table td.n.reste{color:#9c4a12;font-weight:600}
.av-table td.n.av-zero{color:#8a2f16;font-weight:700}
.av-livre a{display:flex;flex-direction:column;gap:1px;color:var(--encre);text-decoration:none}
.av-livre a:hover .t-fr,.av-livre a:focus-visible .t-fr{color:var(--or-f);text-decoration:underline}
.av-livre .t-ar{font-family:var(--amiri);font-size:1.1rem;line-height:1.85;color:var(--encre)}
.av-livre .t-fr{font-size:.88rem;color:var(--encre-2)}
.av-barre{display:inline-block;width:110px;height:8px;border-radius:99px;background:var(--fond-2);border:1px solid var(--ligne-2);overflow:hidden;vertical-align:middle}
/* Section « Dernières livraisons des trois IA » (page avancement) */
.av-act{min-width:640px}
.av-act .av-livr{font-size:.9rem;color:var(--encre);overflow-wrap:anywhere;max-width:720px;line-height:1.55}
.av-act .av-date{color:var(--encre-2);font-size:.86rem}
.av-act .chip-sujet{font-weight:700;letter-spacing:.02em;white-space:nowrap}
.av-barre span{display:block;height:100%;border-radius:99px}
.av-table .pct{font-size:.8rem;color:var(--encre-2);font-variant-numeric:tabular-nums;white-space:nowrap}
.av-table .chip-sujet{background:transparent}
@media (max-width:640px){
.av-bloc{padding:0 10px;margin:18px auto}
.av-note{font-size:.88rem}
}

/* ============================================================
   Z98 — Appareil de commentaire refondu (audit mise en page).
   Géométrie : la mesure de lecture des leçons commentées = celle
   des leçons simples (656px) ; le rail 20rem est un débord du
   contenu, jamais une soustraction au texte. Notes fermées par
   défaut (✦→1,2,3 numérotées en compteur CSS), cartes reliées à
   leur ancre par la même numérotation. Registre typographique
   d'édition savante : petites capitales, pas d'emoji.
   ============================================================ */
.essentiel-comm{display:flex;flex-wrap:wrap;gap:.8rem;align-items:flex-start;
  background:linear-gradient(135deg,var(--carte-2),var(--carte));border:1px solid var(--ligne);
  border-inline-start:5px solid var(--olive);border-radius:10px;
  padding:.9rem 1rem;margin:1.2rem 0}
.essentiel-comm .puce{font-size:1.3rem;line-height:1;color:var(--olive-f)}
.essentiel-comm .texte{flex:1 1 24ch}
.essentiel-comm .texte strong{color:var(--olive-f);display:block;margin-bottom:.1rem}
.essentiel-comm .texte p{margin:.2rem 0;font-size:.98rem}
.essentiel-comm .compte{font-size:.75rem;font-weight:700;color:var(--olive-f);
  background:var(--carte);border:1px solid var(--ligne);border-radius:999px;
  padding:.15rem .7rem;white-space:nowrap;align-self:center}

/* — ancre numérotée dans le texte + note pliable — */
article.avec-notes{counter-reset:note-com}
.contenu :is(h1,h2,h3,h4,p,blockquote,ul,ol,li){position:relative}
article.avec-notes :is(p,h1,h2,h3,h4,h5,h6,li,blockquote){position:relative}
.ancre-comm{white-space:nowrap;cursor:pointer;counter-increment:note-com}
.ancre-comm > input{position:absolute;opacity:0;pointer-events:none}
.ancre-comm .num{display:inline-flex;align-items:center;justify-content:center;
  min-width:1.3em;height:1.3em;margin:0 .18em;border-radius:50%;
  background:var(--or-p);color:#7a5a17;border:1px solid var(--or);
  font-size:.72em;font-weight:800;vertical-align:super}
.ancre-comm .num::before{content:counter(note-com)}
.ancre-comm > input:checked ~ .num{background:var(--or-f);color:#fffdf6;border-color:var(--or-f)}
.ancre-comm > input:focus-visible ~ .num{outline:2px solid var(--or);outline-offset:2px}
.ancre-comm .note{display:none;white-space:normal}
@media (max-width:1059px){
  .ancre-comm > input:checked ~ .note{display:block;margin:.5rem 0}
  .ancre-comm > input:checked ~ .note .carte-note{border-inline-start:4px solid var(--or)}
}
@media (min-width:1060px){
  main.lecture.avec-notes{max-width:1240px}
  .contenu.avec-notes{max-width:1080px;--marge-comm:20rem;padding-inline-end:var(--marge-comm)}
  .ancre-comm > input:checked ~ .note{display:block;position:absolute;z-index:2;
    inset-inline-start:calc(100% + 1.4rem);width:calc(var(--marge-comm) - 2.2rem);
    font-size:.84rem;line-height:1.55}
}

/* — carte de note typée : pastille numérotée + étiquette en petites caps — */
.carte-note{display:block;background:var(--carte);border:1px solid var(--ligne);
  border-radius:10px;padding:.8rem .95rem;box-shadow:0 1px 3px rgba(60,50,30,.08)}
.ancre-comm .note .carte-note::before{content:counter(note-com);
  display:inline-flex;align-items:center;justify-content:center;
  min-width:1.55em;height:1.55em;margin-inline-end:.5rem;border-radius:50%;
  background:var(--or-f);color:#fffdf6;font-size:.82rem;font-weight:800;
  vertical-align:middle}
.carte-note .type{font-size:.68rem;font-weight:800;letter-spacing:.07em;
  text-transform:uppercase;
  display:inline-flex;align-items:center;gap:.3rem;padding:.2rem .6rem;
  border-radius:999px;margin:0 0 .5rem;vertical-align:middle}
.t-def{background:#e7ebf3;color:#3f4d6b}
.t-regle{background:#eef1e4;color:#3c4818}
.t-debat{background:#f7e6dd;color:#8c4212}
.t-attention{background:#fbeaea;color:#a33a3a}
.t-methode{background:#eef4ee;color:#3f7a46}
.t-langue{background:var(--or-p);color:#7a5a17}
.carte-note .note-txt{display:block;margin:0;line-height:1.55}
.carte-note .num-note{display:inline-block;font-size:.75rem;font-weight:800;
  color:var(--or-f);margin-inline-end:.4rem}

/* — bloc de fin : à retenir, notes libres, explication, vocabulaire —
   séparé du texte par un filet à accent doré, comme une fin de
   chapitre d'édition savante. */
.commentaire{margin:1.6rem 0 0}
.comm-fin{margin:2.4rem 0 0;display:grid;gap:1.2rem;position:relative;
  border-top:1px solid var(--ligne-2);padding-top:1.4rem}
.comm-fin::before{content:"";position:absolute;top:-2px;inset-inline-start:0;
  width:104px;height:3px;border-radius:2px;background:var(--or)}
.comm-fin h3{margin:0 0 .4rem;font-size:.78rem;text-transform:uppercase;
  letter-spacing:.09em;color:var(--olive-f);font-weight:800}
.comm-retenir{background:var(--carte-2);border:1px solid var(--ligne);
  border-inline-start:4px solid var(--olive);border-radius:10px;
  padding:1rem 1.2rem;margin:0}
.comm-retenir ul{list-style:none;margin:0;padding:0}
.comm-retenir li{display:flex;gap:.5rem;align-items:baseline;margin:.4rem 0;font-size:.97rem}
.comm-retenir li::before{content:"✓";color:var(--olive);font-weight:800;flex:none}
.comm-retenir li > span{min-width:0}
.comm-notes-libres{display:flex;flex-direction:column;gap:12px;margin:.2rem 0}
.comm-explication{margin:.2rem 0}
.comm-explication p{margin:.5em 0;line-height:1.8}
.comm-vocab{width:100%;border-collapse:collapse;margin:.6rem 0;
  background:var(--carte);border:1px solid var(--ligne)}
.comm-vocab th{background:var(--carte-2);font-size:.68rem;text-transform:uppercase;
  letter-spacing:.08em;color:var(--gris);text-align:start;padding:.55rem .8rem;
  border-bottom:1px solid var(--ligne-2)}
.comm-vocab td{border-top:1px dashed var(--ligne);padding:.5rem .8rem;vertical-align:top}
.comm-vocab tbody tr:first-child td{border-top:0}
.comm-v-ar{font-family:var(--naskh);font-size:1.08rem;white-space:nowrap;color:var(--encre)}
.comm-v-tr{color:var(--encre-2);font-style:italic;white-space:nowrap}
.comm-avert{background:#f6e3d8;border:1px solid #e4c4ae;border-radius:10px;
  padding:.7rem .9rem;font-size:.9rem;color:#7c3a12;margin:0}
.comm-sig{font-size:.75rem;color:var(--gris);border-top:1px dashed var(--ligne);
  padding-top:.5rem;margin:1rem 0 0}
.comm-sig .comm-ar{margin-inline-start:.4rem}
@media (max-width:640px){
  .comm-vocab{display:block;overflow-x:auto}
}

/* ==============================================================
   Z2-103 — édition de prestige : le contenu savant quitte le
   pavé de texte. Les 10 classes structurelles du corpus (repérées
   par inventaire JSON) reçoivent un habillage d'édition ; le corps
   courant passe en justification française avec lettrines.
   ============================================================== */

/* — 1. le texte fondateur (matn-box, 367 leçons) : cadre de
      manuscrit cousu d'or, zellige filigrané, médaillon centré — */
.matn-box{position:relative;background:var(--carte-2);border:1px solid var(--ligne-2);
  border-radius:12px;padding:1.9em 1.8em 1.5em;margin:1.9em 0;
  box-shadow:0 8px 22px -16px rgba(90,70,30,.5)}
.matn-box::before{content:"";position:absolute;inset:7px;border:1px solid rgba(169,130,31,.45);
  border-radius:8px;pointer-events:none}
.matn-box::after{content:"";position:absolute;inset:0;border-radius:inherit;background:var(--motif-or);
  background-size:84px 84px;opacity:.05;pointer-events:none}
.matn-box > *{position:relative;z-index:1}
.matn-label{display:table;margin:-2.9rem auto .9rem;background:var(--or-f);color:#fffdf6;
  font-size:.66rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;
  padding:.32rem 1.05rem;border-radius:999px;box-shadow:0 0 0 3px var(--carte);
  position:relative;z-index:2}

/* — 2. tables d'érudition (matn-table, 212) : filets fins, rythme pair — */
.matn-table{width:100%;border-collapse:collapse;margin:1.4em 0;background:var(--carte);
  border:1px solid var(--ligne-2);font-size:.95rem}
.matn-table td{border:1px solid var(--ligne);padding:.55em .8em;vertical-align:top;
  line-height:1.7}
.matn-table tr:nth-child(odd) td{background:var(--carte-2)}

/* — 3. fiche savante d'en-tête (lesson-meta, 143) — */
.lesson-meta{display:grid;grid-template-columns:auto 1fr;gap:.3em .9em;margin:1.5em 0;
  padding:1em 1.2em;background:var(--carte-2);border:1px solid var(--ligne);
  border-radius:10px;border-inline-start:4px solid var(--or);font-size:.94rem}
.lesson-meta dt{font-weight:800;color:var(--olive-f)}
.lesson-meta dd{margin:0;color:var(--encre-2);min-width:0}

/* — 4. pastille du numéro de leçon (lesson-badge, 66) — */
.lesson-badge{display:table;margin:.2em 0 1.1em;font-size:.72rem;font-weight:800;
  letter-spacing:.12em;text-transform:uppercase;color:var(--or-f);
  border:1px solid var(--or);border-radius:999px;padding:.25rem .95rem;background:var(--carte)}

/* — 5. appareil savant : notes du traducteur, réponses, apparatus du matn — */
.ndt{font-size:.9rem;color:var(--gris);border-inline-start:3px solid var(--ligne-2);
  padding-inline-start:.9em;font-style:italic}
.answer{background:#eef1e0;border:1px solid #d6dcc0;border-radius:10px;
  padding:.8em 1em;margin:1.2em 0;color:#3c4818}
.answer::before{content:"Réponse — ";font-weight:800;letter-spacing:.04em}
.matn-note,.matn-translation,.citation-note{font-size:.92rem;color:var(--encre-2)}
.matn-translation{font-style:italic}
.citation-note{color:var(--gris);font-size:.86rem}
.lexique{list-style:none;padding:0;margin:1.2em 0;border-top:1px solid var(--ligne)}
.lexique li{padding:.5em 0;border-bottom:1px dashed var(--ligne)}
.matn{font-size:1.04rem}

/* — 6. lettrine d'édition (posée au rendu par poser_lettrines) — */
.lettrine{float:left;font-size:2.9em;line-height:.82;padding:.06em .14em 0 0;
  color:var(--or-f);font-weight:600}

/* — 7. justification française : corps courant en bandes droites,
      césure, retrait des paragraphes de suite — */
.contenu p{text-align:justify;hyphens:auto;-webkit-hyphens:auto;line-height:1.75}
.contenu p + p{text-indent:1.55em}

/* — 8. intertitres : la rosette remplace le losange ; frise au-dessus
      de la fin du commentaire (bord de reliure) — */
.contenu h2::before{content:"";inset-inline-start:2px;top:.42em;width:15px;height:15px;
  background:var(--rosette) center/contain no-repeat;transform:none;opacity:.8}
.contenu h2{padding-inline-start:28px}
.comm-fin::after{content:"";position:absolute;top:-1.45rem;inset-inline:0;height:14px;
  background:var(--frise) repeat-x 0 0/auto 14px;opacity:.8;pointer-events:none}

/\* =+
   Z2-96 — refonte graphique du milieu (audit direction artistique)
   Un seul thème : jour permanent. Hiérarchie cycle → niveau → carte.
   ============================================================== */

/* plateau des cycles teinté : 3 valeurs nettes page / plateau / carte */
.cycle-corps{background:rgba(237,223,194,.45);padding:14px 18px 16px}

/* rythme unique : 44 entre rayonnages, 14 entre tablettes */
details.cycle{margin:44px 0 16px}
details.niveau{margin:14px 0;scroll-margin-top:86px}
details.niveau>summary.niveau-tete{gap:14px;padding:13px 18px}
.niveau-corps{padding:6px 16px 16px}
.niveau-filet{margin-inline:6px}
details.cycle,.cycle{scroll-margin-top:78px}

/* cartes : titres arabes bornés, pieds alignés sur la même ligne de sol */
.carte .t-ar{font-size:1.32rem;line-height:1.85;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}
.carte .t-fr{flex:0 0 auto}
.carte-pied{margin-top:auto}
.carte .puces{justify-content:center}

/* la carte orpheline d'une rangée impaire occupe toute la largeur */
.grille>.carte-cadre:last-child:nth-child(odd){grid-column:1/-1}
.grille>.carte-cadre:last-child:nth-child(odd) .carte{text-align:center}
.grille>.carte-cadre:last-child:nth-child(odd) .carte .puces{justify-content:center}
.grille>.carte-cadre:last-child:nth-child(odd) .carte .t-fr{margin-inline:auto}

/* la mini-barre ne parle que s'il reste du travail à montrer */
.carte.fait .mini-barre{display:none}
.mini-barre{height:4px}

/* hiérarchie arabe remise dans l'ordre : cycle > niveau > carte */
.cycle-titres h2{font-size:1.5rem}
.niveau-lib .niveau-ar{font-size:1.28rem;color:var(--encre-2)}

/* une seule voix forte par étage : chiffre or au cycle, pilule muette au niveau */
.cycle-compte{background:rgba(255,252,243,.85);border-color:var(--cycle,#8a651c);color:var(--cycle-nuit,#4a3210);font-weight:700}
.niveau-n{background:transparent;border-color:var(--ligne);color:var(--gris);letter-spacing:.07em}

/* chips calmes ; seule la matière (chip-sujet) a le droit de parler */
.chip{font-size:.72rem;letter-spacing:.07em;padding:2px 10px;background:transparent;border-color:var(--ligne)}
.chip-sujet{color:var(--sujet);border-color:var(--sujet);font-weight:700}

/* barre de série flottante discrète */
.cycle-nav{box-shadow:0 4px 12px -10px rgba(70,50,15,.35)}

/* leçon : mesure de lecture ~66 caractères + respirations */
.contenu{max-width:760px}
.pn{max-width:760px}
@media (min-width:900px){.contenu{padding:46px 52px 42px}}

/* leçon : arabe incrusté à l'échelle du texte qui le porte */
.contenu h1 [lang="ar"],.contenu h2 [lang="ar"],.contenu h3 [lang="ar"],.contenu h4 [lang="ar"],
.contenu p [lang="ar"],.contenu li [lang="ar"],.contenu td [lang="ar"]{font-size:1.12em;line-height:1.9}
.contenu blockquote [lang="ar"]{font-size:1.28em;line-height:2.05}

/* leçon : échelle typographique à paliers visibles */
.contenu h1{font-size:1.9rem}
.contenu h2{font-size:1.45rem;margin:2.2em 0 .8em}
.contenu h3{font-size:1.18rem}
.contenu h4{font-size:1rem;font-weight:700}

/* leçon : bulles repassées à la palette parchemin / olive / or / terracotta */
.t-def{background:#f3e9cf;color:#7a5a17;border-color:#d9c58f}
.t-regle{background:#eef1e0;color:#3c4818}
.t-debat{background:#f7e6d9;color:#8c4212}
.t-attention{background:#f6e0d2;color:#8c3210}
.t-methode{background:#f0f2e2;color:#4c5d1f}

/* leçon : pager unifié + citation posée comme exception calme */
.pn a,.pn .pn-vide,.pn .pn-sommaire{min-height:58px;border-radius:10px;display:flex;flex-direction:column;justify-content:center}
.contenu blockquote{background:var(--carte-2);border-radius:0 8px 8px 0;padding:.75em 1.1em;margin:1.2em 0}

/* avancement : points d'ancrage visuels dans la page de données */
.av-bloc h2{font-size:1.05rem;text-transform:uppercase;letter-spacing:.1em;color:var(--olive-f);border-bottom:1px solid var(--ligne-2);padding-bottom:8px;margin:0 0 14px}
.av-table td{padding:12px 14px}
.av-act .av-livr{max-width:64ch;color:var(--encre-2);font-size:.88rem}
.av-table .pct{color:var(--olive-f);font-weight:700}

/* bandeau de chiffres du héros : étiquettes alignées sur une même ligne */
.stat span{display:block;min-height:2.4em;font-size:.72rem;letter-spacing:.08em}

/* pied de page : bande ornementale slim (le texte a été supprimé) */
.pied .interieur{padding:16px 22px 18px}
"""

# Feuille de style externe (scripts/site-style.css) si présente :
# permet de faire évoluer le design sans toucher à la constante embarquée.
_CSS_EXTERNE = Path(__file__).resolve().parent / 'site-style.css'
if _CSS_EXTERNE.exists():
    CSS = _CSS_EXTERNE.read_text(encoding='utf-8')

RECHERCHE_JS = r"""/* Moteur de recherche du Minhaj — JS pur, aucune dépendance.
 * Recherche par titre et par texte des leçons transcrites, en français
 * comme en arabe : la requête et l'index sont normalisés de la même façon
 * (voyelles courtes arabes retirées, hamzas unifiées, accents français retirés).
 * L'extrait affiché est recadré dans le texte d'origine (arabe vocalisé conservé).
 */
(function (globale) {
'use strict';

/* Normalisation rapide (utilisée sur tout l'index à la première recherche). */
function normaliser(s) {
  return String(s).toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]/g, '')
    .replace(/[\u0623\u0625\u0622\u0671]/g, '\u0627')
    .replace(/\u0649/g, '\u064a')
    .replace(/\u0153/g, 'oe').replace(/\u00e6/g, 'ae')
    .replace(/\s+/g, ' ').trim();
}

/* Normalisation avec carte vers les positions d'origine (pour les extraits).
 * Règles identiques à normaliser() : les positions restent donc alignées. */
function normaliserCarte(s) {
  var t = '', m = [], esp = true;
  for (var i = 0; i < s.length; i++) {
    var d = s.charAt(i).toLowerCase().normalize('NFD');
    for (var j = 0; j < d.length; j++) {
      var c = d.charAt(j), k = d.charCodeAt(j);
      if ((k >= 0x0300 && k <= 0x036f) || (k >= 0x0610 && k <= 0x061a) ||
          (k >= 0x064b && k <= 0x065f) || k === 0x0670 || k === 0x0640 ||
          (k >= 0x06d6 && k <= 0x06ed)) continue;
      var reps;
      if (k === 0x0623 || k === 0x0625 || k === 0x0622 || k === 0x0671) reps = ['\u0627'];
      else if (k === 0x0649) reps = ['\u064a'];
      else if (k === 0x0153) reps = ['o', 'e'];
      else if (k === 0x00e6) reps = ['a', 'e'];
      else reps = [c];
      for (var q = 0; q < reps.length; q++) {
        var rc = reps[q];
        if (/\s/.test(rc)) { if (!esp) { t += ' '; m.push(i); esp = true; } }
        else { t += rc; m.push(i); esp = false; }
      }
    }
  }
  while (t.length && t.charAt(t.length - 1) === ' ') { t = t.slice(0, -1); m.pop(); }
  return { t: t, m: m };
}

function ech(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

var etat = { pret: false, donnees: null };

function preparer(donnees) {
  var livres = (donnees.books || []).map(function (b) {
    return { titre: b.t || '', nt: normaliser((b.t || '') + ' ' + (b.ta || '')), url: b.u || '#' };
  });
  var lecons = (donnees.lecons || []).map(function (l) {
    return {
      b: l.b, docId: l.d, titre: l.t || '', url: l.u || '#', x: l.x || '',
      nt: normaliser((l.t || '') + ' ' + (l.ta || '')), nx: null
    };
  });
  return { books: livres, lecons: lecons };
}

/* Extrait recadré dans le texte d'origine, avec surlignage du terme. */
function extrait(l, termes) {
  if (!l.x) return '';
  var carte = normaliserCarte(l.x);
  var nt = carte.t, m = carte.m, pos = -1, lg = 0;
  for (var k = 0; k < termes.length; k++) {
    var p = nt.indexOf(termes[k]);
    if (p !== -1 && (pos === -1 || p < pos)) { pos = p; lg = termes[k].length; }
  }
  var brut = l.x, d, f;
  if (pos === -1) { d = 0; f = Math.min(180, brut.length); }
  else {
    var rd = m[pos] || 0;
    var rf = (m[Math.min(pos + lg - 1, m.length - 1)] || rd) + 1;
    d = Math.max(0, rd - 80); f = Math.min(brut.length, rf + 110);
  }
  var morceau = brut.slice(d, f).replace(/\s+/g, ' ').trim();
  var cm = normaliserCarte(morceau), im = -1, it = 0;
  for (var k2 = 0; k2 < termes.length; k2++) {
    var p2 = cm.t.indexOf(termes[k2]);
    if (p2 !== -1) { im = p2; it = termes[k2].length; break; }
  }
  if (im !== -1) {
    var jd = cm.m[im] || 0;
    var jf = (cm.m[Math.min(im + it - 1, cm.m.length - 1)] || jd) + 1;
    return ech(morceau.slice(0, jd)) + '<mark>' + ech(morceau.slice(jd, jf)) + '</mark>' + ech(morceau.slice(jf));
  }
  return ech(morceau);
}

function chercher(requete) {
  if (!etat.pret) throw new Error('index non chargé');
  var qn = normaliser(requete).trim();
  var termes = qn ? qn.split(' ') : [];
  if (!termes.length) return { total: 0, resultats: [] };
  var res = [];
  etat.donnees.books.forEach(function (b, i) {
    var ok = termes.every(function (t) { return b.nt.indexOf(t) !== -1; });
    if (ok) res.push({ type: 'livre', score: 60 + (b.nt.indexOf(qn) === 0 ? 25 : 0), i: i });
  });
  etat.donnees.lecons.forEach(function (l, i) {
    if (l.nx === null) l.nx = normaliser(l.x);
    var dt = 0, dx = 0;
    for (var k = 0; k < termes.length; k++) {
      if (l.nt.indexOf(termes[k]) !== -1) dt++;
      if (l.nx.indexOf(termes[k]) !== -1) dx++;
    }
    if (dt + dx < termes.length) return;
    var s = 40 * dt + 26 * dx + ((l.nt.indexOf(qn) !== -1 || l.nx.indexOf(qn) !== -1) ? 30 : 0);
    res.push({ type: 'lecon', score: s, i: i });
  });
  res.sort(function (a, b) { return b.score - a.score; });
  var total = res.length;
  var resultats = res.slice(0, 50).map(function (x) {
    if (x.type === 'livre') {
      var b = etat.donnees.books[x.i];
      return { type: 'livre', titre: ech(b.titre), url: b.url };
    }
    var l = etat.donnees.lecons[x.i];
    var b2 = etat.donnees.books[l.b] || { titre: '' };
    return { type: 'lecon', titre: ech(l.titre), sousTitre: ech(b2.titre), url: l.url, extrait: extrait(l, termes) };
  });
  return { total: total, resultats: resultats };
}

/* Carte « b:d » -> entrée de leçon, pour l'ajout progressif des textes
 * complets arrivant par fragments (voir ajouterTexte). */
var indexLecons = {};

function definirDonnees(d) {
  etat.donnees = preparer(d);
  indexLecons = {};
  etat.donnees.lecons.forEach(function (l) { indexLecons[l.b + ':' + l.docId] = l; });
  etat.pret = true;
}

/* Ajout de fragments de texte complet chargés en arrière-plan : la recherche
 * suivante couvre aussi le contenu des leçons. Accepte soit une liste de
 * fragments {cycle, paires} (window.MINHAJ_TEXTE), soit une liste directe
 * de paires {b, d, x}. Retourne le nombre de documents enrichis. */
function ajouterTexte(fragments) {
  if (!etat.pret) return 0;
  var n = 0;
  (fragments || []).forEach(function (fr) {
    var paires = fr && fr.paires ? fr.paires : [fr];
    paires.forEach(function (p) {
      var l = indexLecons[p.b + ':' + p.d];
      if (l && p.x) { l.x = p.x; l.nx = null; n++; }
    });
  });
  return n;
}

function installerUI(opts) {
  var input = opts.input, cont = opts.conteneur, statut = opts.statut || null;
  var charge = false, enCours = false, minuteur = null;
  function rendre(r) {
    var h = '<p class="r-compte">' + r.total + ' résultat' + (r.total > 1 ? 's' : '') +
      (r.total > 50 ? ' — les 50 premiers sont affichés' : '') + '</p>';
    if (!r.total) h += '<p class="r-compte">Aucun résultat. Essayer un autre mot — français ou arabe (les voyelles courtes arabes sont ignorées).</p>';
    h += '<ol>';
    r.resultats.forEach(function (x) {
      if (x.type === 'livre') {
        h += '<li class="r-livre"><span class="r-titre"><a href="' + x.url + '">' + x.titre + '</a></span>' +
             '<span class="r-livre-n">livre</span></li>';
      } else {
        h += '<li class="r-lecon"><span class="r-titre"><a href="' + x.url + '">' + x.titre + '</a></span>' +
             '<span class="r-livre-n">' + x.sousTitre + '</span>' +
             (x.extrait ? '<p class="r-extrait" dir="auto">' + x.extrait + '</p>' : '') + '</li>';
      }
    });
    h += '</ol>';
    cont.innerHTML = h;
  }
  function lancer() {
    var q = input.value || '';
    if (q.trim().length < 2) { cont.innerHTML = ''; if (statut) statut.hidden = true; return; }
    if (!charge) { charger(); return; }
    var r;
    try { r = chercher(q); } catch (e) { charger(); return; }
    rendre(r);
  }
  function charger() {
    if (charge || enCours) return;
    enCours = true;
    if (statut) { statut.hidden = false; statut.textContent = 'Chargement de l\u2019index de recherche\u2026'; }
    opts.chargerIndex(function () {
      enCours = false; charge = true;
      if (statut) statut.hidden = true;
      lancer();
    }, function (msg) {
      enCours = false;
      if (statut) { statut.hidden = false; statut.textContent = 'Impossible de charger l\u2019index de recherche.' + (msg ? ' ' + msg : ''); }
    });
  }
  input.addEventListener('focus', charger);
  input.addEventListener('input', function () {
    if (minuteur) clearTimeout(minuteur);
    minuteur = setTimeout(lancer, 150);
  });
  return { lancer: lancer };
}

globale.MinhajRecherche = {
  normaliser: normaliser,
  definirDonnees: definirDonnees,
  ajouterTexte: ajouterTexte,
  pret: function () { return etat.pret; },
  chercher: chercher,
  installerUI: installerUI
};
})(window);
"""

BANDEAU_CSS = ('<style>.bandeau{background:#f1d9a0;border-bottom:2px solid #a67c00;color:#33291a;'
               'text-align:center;font-size:.85rem;padding:7px 14px;font-family:Georgia,serif}'
               '.bandeau a{color:#8a5616;font-weight:bold}</style>')

# ---------------------------------------------------------------------------
# Extraction de texte
# ---------------------------------------------------------------------------

class ExtracteurTexte(HTMLParser):
    """htmlFr -> texte brut : balises retirées, entités décodées, espaces compactés."""

    BLOCS = ('p', 'br', 'h1', 'h2', 'h3', 'h4', 'h5', 'li', 'div', 'tr', 'dt', 'dd')

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.morceaux = []
        self.ignorer = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.ignorer += 1
        elif tag in self.BLOCS:
            self.morceaux.append(' ')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            if self.ignorer:
                self.ignorer -= 1
        elif tag in self.BLOCS:
            self.morceaux.append(' ')

    def handle_data(self, data):
        if not self.ignorer:
            self.morceaux.append(data)


def texte_plain(fragment):
    if not fragment:
        return ''
    ex = ExtracteurTexte()
    try:
        ex.feed(fragment)
        ex.close()
    except Exception:
        pass
    return re.sub(r'\s+', ' ', ''.join(ex.morceaux)).strip()


def esc(s):
    return html_mod.escape(str(s), quote=True)


def url_lecon(doc_id):
    """docId -> nom de fichier / segment d'URL (encodage % si nécessaire)."""
    return quote(doc_id, safe='')


# ---------------------------------------------------------------------------
# Retrait de l’apparat de livraison AU RENDU (les données ne bougent jamais)
# ---------------------------------------------------------------------------

# Les fichiers content/books/*.json portent, pour 45 documents du primaire-
# collège (hadith-2es pdf-16…31, hadith-3es pdf-mut23h2x-390…418), un
# « apparat de preuve de la livraison » : notes internes de production
# (chaînes de passes, claims, contrôles de livraison, points restés ouverts)
# posées en queue du htmlFr par l’IA de transcription. Ce scaffolding de
# livraison ne relève pas de la leçon publiée : il est retiré AU RENDU par le
# présent filtre, appliqué en mémoire au chargement — AVANT pages, index de
# recherche et extraits. Les données sources ne sont JAMAIS modifiées
# (protocole : content/books/*.json hors de la zone IA-1) ; quand le
# propriétaire de la zone nettoiera ses données, le filtre deviendra sans
# effet. Trois formes consignées (cartographie R719, scripts/qa-apparat.py) :
#   A. bloc autonome   « <h2>L’apparat de preuve de la livraison</h2> » —
#      retiré avec tout ce qui suit jusqu’à la fin du document ou au
#      prochain <h2> (40 leçons : hadith-2es pdf-16…31, hadith-3es 395…418) ;
#   B. titre mixte     « Les subtilités de la leçon et l’apparat de preuve de
#      la livraison » (5 leçons : 390…394) — le titre est rendu « Les
#      subtilités de la leçon », les paragraphes d’entête de livraison
#      immédiats (« Chaîne de production de la passe… », « Cette livraison a
#      été faite… ») sont retirés, les subtilités savantes qui suivent sont
#      conservées ;
#   C. rubrique de sommaire « l’apparat de preuve… » en fin de <h1> de leçon
#      (6 leçons : 395, 414…418, variantes «, l’apparat… » / « et l’apparat… » /
#      « l’apparat de preuve complet… ») — retirée une fois le bloc absent du
#      rendu, pour que le sommaire ne promette plus une section qui n’est plus
#      affichée ;
#   D. références croisées « (voir l’apparat…) » — 9 parenthèses entières —
#      et références enchâssées ou de fin de phrase «…, voir l’apparat) »,
#      «… — voir l’apparat) », «… voir l’apparat] » (crochet de citation),
#      «… — voir l’apparat. » — 12 occurrences — : la référence devient
#      pendante une fois le bloc masqué, elle est retirée en gardant la
#      justification savante qui l’entoure (21 occurrences au corpus, toutes
#      dans des notes de transcription ; le mot « apparat » subsiste ailleurs
#      pour l’apparat critique du traducteur et les « objets d’apparat » du
#      droit des successions — jamais touchés) ;
#   E. paires dt/dd de livraison du <dl class="lesson-meta"> : « Versets du
#      cache », « Preuves de la passe », « État de la passe » (403…409),
#      « Statut de la livraison », « Trace de la passe » (401, 402) — 24
#      paires — retirées ; « Source du cours » (rubrique standard de 6
#      livres) et « Plan du cours imprimé » (plan de la leçon imprimée,
#      utile au lecteur) sont conservés.

_RE_APPARAT_H2 = re.compile(r'<h2[^>]*>\s*L’apparat de preuve de la livraison\s*</h2>')
_RE_APPARAT_MIX = re.compile(r'<h2[^>]*>\s*Les subtilités de la leçon et l’apparat de preuve de la livraison\s*</h2>')
_RE_APPARAT_SCAFF = re.compile(r'<p>(?:Chaîne de production de la passe|Cette livraison a été faite)\b.*?</p>', re.S)
_RE_APPARAT_RUBRIQUE = re.compile(r'\s*(?:[,;]\s*)?(?:et\s+)?l’apparat de preuve[^<]*</h1>')
_RE_APPARAT_PAREN = re.compile(r'\s*\(voir l’apparat[^)<]{0,60}\)')
_RE_APPARAT_QUEUE = re.compile(r'\s*(?:[,;]|[—–-])\s*voir l’apparat[^)<>\]]{0,60}?([)\]])')
_RE_APPARAT_FIN = re.compile(r'\s*[—–-]\s*voir l’apparat\s*\.')
_RE_APPARAT_DL = re.compile(r'\s*<dt>(?:Versets du cache|Preuves de la passe|État de la passe|Statut de la livraison|Trace de la passe)</dt>\s*<dd>.*?</dd>', re.S)

APPARAT_STATS = {'blocs': 0, 'paragraphes': 0, 'rubriques': 0, 'references': 0, 'paires': 0, 'octets': 0}

_RE_H1_VIDE = re.compile(r'<h1[^>]*>(?:\s|<br\s*/?>|&nbsp;)*</h1>', re.I)


def normaliser_titres(html):
    """Retire au rendu les titres h1 VIDES (balise sans aucun texte) — le
    h1 de la page est garanti par page_lecon()/page_introduction().
    Audit R713 : 1 leçon portait un <h1></h1> orphelin (taqtit-tanawi-1
    docId 19324). Données sources intouchées."""
    return _RE_H1_VIDE.sub('', html)


def nettoyer_apparat(html):
    """Retire l’apparat de livraison au rendu — données sources intouchées."""
    if ('apparat de preuve' not in html and 'Chaîne de production' not in html
            and 'Cette livraison a été faite' not in html and 'voir l’apparat' not in html):
        return html
    avant = len(html)

    # A — bloc autonome : h2 + contenu jusqu’à la fin ou au prochain <h2
    m = _RE_APPARAT_H2.search(html)
    if m:
        nxt = html.find('<h2', m.end())
        html = html[:m.start()] + (html[nxt:] if nxt != -1 else '')
        APPARAT_STATS['blocs'] += 1

    # B — titres mixtes : paragraphes d’entête de livraison immédiats retirés
    morceaux, pos = [], 0
    for m in _RE_APPARAT_MIX.finditer(html):
        debut, fin = m.span()
        morceaux.append(html[pos:debut])
        k, retire = fin, 0
        while True:
            j = k
            while j < len(html) and html[j] in ' \t\r\n':
                j += 1
            sm = _RE_APPARAT_SCAFF.match(html, j)
            if not sm:
                break
            k = sm.end()
            retire += 1
        morceaux.append('<h2>Les subtilités de la leçon</h2>')
        APPARAT_STATS['paragraphes'] += retire
        pos = k
    if morceaux:
        morceaux.append(html[pos:])
        html = ''.join(morceaux)

    # C — rubrique d’apparat en fin de <h1> de sommaire de leçon
    html, n_rub = _RE_APPARAT_RUBRIQUE.subn('</h1>', html)
    APPARAT_STATS['rubriques'] += n_rub

    # D — références croisées devenues pendantes (parenthèses entières puis
    #     enchâssées avec garde du fermant, puis fins de phrase)
    html, n1 = _RE_APPARAT_PAREN.subn('', html)
    html, n2 = _RE_APPARAT_QUEUE.subn(r'\1', html)
    html, n3 = _RE_APPARAT_FIN.subn('.', html)
    APPARAT_STATS['references'] += n1 + n2 + n3

    # E — paires dt/dd de livraison du lesson-meta (Source du cours et Plan
    #     du cours imprimé conservés)
    html, n_dd = _RE_APPARAT_DL.subn('', html)
    APPARAT_STATS['paires'] += n_dd

    APPARAT_STATS['octets'] += avant - len(html)
    return html


# ---------------------------------------------------------------------------
# Chargement des données
# ---------------------------------------------------------------------------

def charger_livres(rep_books, manifest, avertissements):
    sujets = {s.get('id'): s for s in (manifest or {}).get('subjects', [])}
    niveaux = {n.get('id'): n for n in (manifest or {}).get('levels', [])}
    books_manifest = (manifest or {}).get('books', [])
    rang_manifest = {b.get('id'): i for i, b in enumerate(books_manifest)}

    livres = []
    for chemin in sorted(Path(rep_books).glob('*.json')):
        slug = chemin.stem
        try:
            data = json.loads(chemin.read_text(encoding='utf-8'))
        except Exception as e:
            avertissements.append(f'{chemin.name} illisible : {e}')
            continue
        lessons = data.get('lessons', []) if isinstance(data, dict) else data
        intro = (data.get('intro') or {}) if isinstance(data, dict) else {}

        sujet = sujets.get(data.get('subject') or '', {})
        niveau = niveaux.get(data.get('level') or '', {})
        sujet_fr = sujet.get('titleFr') or data.get('subjectAr') or data.get('subject') or ''
        sujet_ar = sujet.get('labelAr') or data.get('subjectAr') or ''
        sujet_id = data.get('subject') or ''
        niveau_fr = niveau.get('shortFr') or niveau.get('labelFr') or data.get('levelAr') or ''
        niveau_id = data.get('level') or ''
        niveau_ar = niveau.get('labelAr') or data.get('levelAr') or ''
        cycle = niveau.get('cycle') or 'autre'
        annee = niveau.get('year') or 0

        # introduction
        intro_fr = normaliser_titres(nettoyer_apparat((intro.get('htmlFr') or '').strip()))
        intro_ar = (intro.get('html') or '').strip()
        entree_intro = None
        if intro_fr or intro_ar:
            entree_intro = {
                'titreFr': (intro.get('titleFr') or '').strip() or 'Présentation du manuel',
                'titreAr': (intro.get('titleAr') or '').strip(),
                'htmlFr': intro_fr,
                'htmlAr': intro_ar,
                'texte': texte_plain(intro_fr or intro_ar),
                'docId': (intro.get('docId') or '').strip(),
            }

        # leçons
        lecons = []
        vus = set()
        for i, l in enumerate(lessons):
            did = str(l.get('docId') or '').strip()
            if not did:
                avertissements.append(f'{slug} : leçon {i + 1} sans docId — ignorée')
                continue
            if did in vus:
                avertissements.append(f'{slug} : docId en double {did} — seconde occurrence ignorée')
                continue
            vus.add(did)
            fr = normaliser_titres(nettoyer_apparat(l.get('htmlFr') or ''))
            ok = bool(fr.strip())
            lecons.append({
                'docId': did,
                # numéro du médaillon quand le docId le porte (pdf-N) ; sinon rang de liste
                'num': int(did.split('-', 1)[1]) if did.startswith('pdf-') and did[4:].isdigit() else i + 1,
                'titleFr': (l.get('titleFr') or '').strip(),
                'titleAr': (l.get('titleAr') or '').strip(),
                'pdfUrl': (l.get('pdfUrl') or '').strip(),
                'ok': ok,
                'htmlFr': fr if ok else '',
                # W75 : texte arabe du champ html (leçons du programme ar) — rendu dans
                # page_lecon() via la bascule FR/العربية ; absent => aucune bascule.
                'htmlAr': (nettoyer_apparat(l.get('html') or '') if ok else '').strip(),
                'texte': texte_plain(fr) if ok else '',
            })

        livres.append({
            'slug': slug,
            'ordre': rang_manifest.get(slug, 10_000),
            'titleFr': (data.get('titleFr') or '').strip() or slug,
            'titleAr': (data.get('titleAr') or '').strip(),
            'sujetFr': sujet_fr,
            'sujetAr': sujet_ar,
            'sujetId': sujet_id,
            'niveauFr': niveau_fr,
            'niveauId': niveau_id,
            'niveauAr': niveau_ar,
            'cycle': cycle,
            'annee': annee,
            'pdfUrl': (data.get('pdfUrl') or '').strip(),
            'non_publie': bool(data.get('unpublished')),
            'intro': entree_intro,
            'lecons': lecons,
        })

    #Collision « introduction » avec un docId de leçon ?
    for b in livres:
        if any(l['docId'] == 'introduction' for l in b['lecons']):
            avertissements.append(f"{b['slug']} : une leçon occupe déjà le nom « introduction »")
    livres.sort(key=lambda b: (b['ordre'], b['slug']))
    return livres


# Cycles scolaires (ordre de lecture de la bibliothèque) :
# id, libellé court FR, libellé complet FR, libellé AR, couleur, nuance profonde
CYCLES = [
    # (id, court, long, arabe, couleur pleine, couleur profonde, voile clair de l'en-tête)
    ('ep', 'Primaire', 'Enseignement primaire', 'السلك الابتدائي العتيق', '#4f611d', '#37430f', '#eef0d6'),
    ('es', 'Collège', 'Enseignement secondaire collégial', 'السلك الإعدادي العتيق', '#9c4a12', '#5e2c0a', '#f6e3d4'),
    ('tanawi', 'Lycée', 'Enseignement secondaire qualifiant', 'السلك التأهيلي العتيق', '#7a5418', '#4a3210', '#f3ead8'),
]

# Carte de partage de la traduction (R777, 21 novembre 2026) : manuels
# attribués à chaque IA — atomiques (un livre = un propriétaire), cf.
# scripts-translate/PARTAGE-TRADUCTION.md. Le volume entre parenthèses est
# le nombre de leçons posé au jour du partage ; les compteurs « restantes »
# affichés sur la page avancement sont recalculés à chaque construction
# depuis les livres (plus aucun chiffre de mission codé en dur).
ZONES_PARTAGE = (
    ('IA-1', 'orchestration du site et traduction du lycée',
     'taqtit-tanawi-2/3, fikr-islami-tanawi-2/3, qiraat-tanawi-2/3, '
     'ulum-hadith-tanawi-3, hadith-tanawi-3',
     ('taqtit-tanawi-3', 'taqtit-tanawi-2', 'fikr-islami-tanawi-2',
      'fikr-islami-tanawi-3', 'qiraat-tanawi-2', 'qiraat-tanawi-3',
      'ulum-hadith-tanawi-3', 'hadith-tanawi-3'),
     203),
    ('IA-2', 'traduction du préparatoire',
     'hadith-6ep, rasm-wa-dabt-5ep/6ep, usul-qiyam-4/5/6ep',
     ('hadith-6ep', 'rasm-wa-dabt-5ep', 'rasm-wa-dabt-6ep',
      'usul-qiyam-4ep', 'usul-qiyam-5ep', 'usul-qiyam-6ep'),
     155),
    ('IA-3', 'traduction du secondaire',
     'tajwid-3es, fiqh-3es, tafsir-3es, usul-fiqh-tanawi-2/3, '
     'tafsir-tanawi-3, fikr-islami-tanawi-1',
     ('tajwid-3es', 'fiqh-3es', 'tafsir-3es', 'usul-fiqh-tanawi-2',
      'usul-fiqh-tanawi-3', 'tafsir-tanawi-3', 'fikr-islami-tanawi-1'),
     197),
)


def groupes_niveaux(livres):
    """Regroupe les livres par cycle scolaire puis par année.

    Retourne une liste de dictionnaires :
      {id, court, long, ar, couleur, nuit, total, niveaux: [(id, fr, ar, badge, [livres])]}
    Les livres hors des cycles connus (improbable) tombent dans un groupe « Autres ».
    """
    par_cycle = {}
    for b in livres:
        par_cycle.setdefault(b['cycle'], {}).setdefault(b['niveauId'] or 'autre', []).append(b)

    sections = []
    for cid, court, long_fr, ar, coul, nuit, voile in CYCLES:
        nivs = par_cycle.pop(cid, {})
        if not nivs:
            continue
        paires = []
        for nid in sorted(nivs, key=lambda x: (min((b['annee'] for b in nivs[x]), default=0), x)):
            bs = sorted(nivs[nid], key=lambda b: b['ordre'])
            badge = (bs[0]['niveauFr'].split(' ')[0] if bs[0]['niveauFr'] else '') or nid
            paires.append((nid, bs[0]['niveauFr'], bs[0]['niveauAr'], badge, bs))
        sections.append({
            'id': cid, 'court': court, 'long': long_fr, 'ar': ar,
            'couleur': coul, 'nuit': nuit, 'voile': voile,
            'total': sum(len(p[4]) for p in paires),
            'niveaux': paires,
        })
    if par_cycle:  # niveaux ou cycles inattendus — filet de sécurité
        reste = [b for nivs in par_cycle.values() for bs in nivs.values() for b in bs]
        sections.append({
            'id': 'autre', 'court': 'Autres', 'long': 'Autres manuels',
            'ar': 'مصنفات أخرى', 'couleur': '#5c5218', 'nuit': '#3a3210',
            'total': len(reste),
            'niveaux': [('autre', 'Autres', '', '•', sorted(reste, key=lambda b: b['ordre']))],
        })
    return sections


def html_niveau_tete(nfr, nar, badge, compte):
    """En-tête d'un sous-onglet niveau — rendu comme <summary>
    (premier enfant d'un <details class="niveau">)."""
    ar_html = (f'<span class="niveau-ar" dir="rtl" lang="ar">{esc(nar)}</span>'
               if nar else '')
    return (f'<summary class="niveau-tete" title="Déplier / replier ce niveau">'
            f'<span class="niveau-badge" aria-hidden="true">{esc(badge)}</span>'
            f'<span class="niveau-lib"><span class="niveau-fr">{esc(nfr)}</span>{ar_html}</span>'
            f'<span class="niveau-filet" aria-hidden="true"></span>'
            f'<span class="niveau-n">{esc(compte)}</span>'
            f'<span class="niveau-chev" aria-hidden="true">'
            f'<svg viewBox="0 0 24 24" width="15" height="15" fill="none" '
            f'stroke="currentColor" stroke-width="2.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
            f'</span>'
            f'<span class="hors-ecran">— appuyer pour déplier ou replier ce niveau</span>'
            f'</summary>')


def html_niveau_accordeon(nid, nfr, nar, badge, bs, rel, ouvert=False):
    """Sous-onglet rétractable d'un niveau scolaire : <details class="niveau">
    imbriqué dans le <details class="cycle"> de sa série. Toujours refermé
    par défaut — Z2-103 : l'ouverture par défaut du premier cycle primaire et
    de son premier niveau (audit Z2-96, « montrer la marchandise ») est
    retirée sur mandat utilisateur (« pourquoi par défaut le premier onglet
    primaire est ouvert ? ») ; les cartes restent dans le DOM (accessibilité,
    recherche navigateur, impression via JS)."""
    compte = f'{len(bs)} manuel{"s" if len(bs) > 1 else ""}'
    return (f'<details class="niveau" id="niveau-{esc(nid)}" data-niveau="{esc(nid)}"'
            + (' open' if ouvert else '') + '>\n'
            + html_niveau_tete(nfr, nar, badge, compte) + '\n'
            + '<div class="niveau-corps">\n' + html_cartes(bs, rel) + '\n</div>\n'
            + '</details>')


def style_cycle(sec):
    """Variables CSS de la palette du cycle — posées sur <details class="cycle">
    pour que les sous-onglets niveaux (badges) héritent de la couleur.
    --cycle-voile : lavis clair de la tête de cycle (chrome parchemin, Z2-97)."""
    return (f'--cycle:{sec["couleur"]};--cycle-nuit:{sec["nuit"]};'
            f'--cycle-voile:{sec["voile"]}')


def html_cycle_bande(sec, indice=None):
    """Bandeau d'un cycle — rendu comme <summary> (onglet rétractable,
    premier enfant d'un <details class="cycle">). Les couleurs viennent des
    variables posées par style_cycle() sur le <details> parent."""
    niveaux_l = ' · '.join(esc(p[1]) for p in sec['niveaux'])
    med = (f'<span class="cycle-medaille" aria-hidden="true">{indice}</span>' if indice
           else '')
    chev = (f'<span class="cycle-chev" aria-hidden="true">'
            f'<svg viewBox="0 0 24 24" width="19" height="19" fill="none" '
            f'stroke="currentColor" stroke-width="2.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
            f'</span>')
    return (f'<summary class="cycle-tete" title="Déplier / replier cette série">{med}'
            f'<span class="cycle-titres"><h2>{esc(sec["long"])}</h2>'
            f'<p class="cycle-meta">{niveaux_l}</p></span>'
            f'<span class="cycle-ar" dir="rtl" lang="ar">{esc(sec["ar"])}</span>'
            f'<span class="cycle-compte">{sec["total"]} manuel{"s" if sec["total"] > 1 else ""}</span>'
            f'{chev}'
            f'<span class="hors-ecran">— appuyer pour déplier ou replier cette série</span>'
            f'</summary>')


def chaine_navigation(livre):
    """Liste ordonnée des pages navigables : introduction puis leçons transcrites."""
    elements = []
    if livre['intro']:
        elements.append({'type': 'intro', 'url': 'introduction.html', 'label': 'Présentation'})
    for l in livre['lecons']:
        if l['ok']:
            elements.append({'type': 'lecon', 'url': url_lecon(l['docId']) + '.html',
                             'label': f"Leçon {l['num']}", 'lecon': l})
    return elements


# ---------------------------------------------------------------------------
# Gabarits de pages
# ---------------------------------------------------------------------------

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='7' fill='%23333e14'/%3E"
           "%3Crect x='10' y='10' width='12' height='12' fill='%23e8cf9a'/%3E"
           "%3Crect x='10' y='10' width='12' height='12' fill='%23e8cf9a' transform='rotate(45 16 16)'/%3E"
           "%3Ccircle cx='16' cy='16' r='2.6' fill='%23333e14'/%3E%3C/svg%3E")

# ---------------------------------------------------------------------------
# Registre de traduction savante + Open Graph / JSON-LD (R715)
# ---------------------------------------------------------------------------

BASE_URL = ''  # posé par main() — URL publique (og:url, JSON-LD, SearchAction)


def charger_registre_savant(depot, avertissements):
    """docIds à traduction SAVANTE (rédigée à la main ou traduite puis validée).
    Sources : 1) scripts-translate/savant-registry.json (fait foi — écrit par
    hand-set.py / llm-translate.ts, docIds nus) ; 2) scripts-ia2/
    savant-registry-ia2.json (sous-registre du protocole deux-IA, docIds
    qualifiés « livre/docId ») ; le savant-registry.json de la racine n'est
    qu'un miroir de publication — divergence = avertissement."""
    chemin = depot / 'scripts-translate' / 'savant-registry.json'
    if not chemin.exists():
        chemin = depot / 'savant-registry.json'
    if not chemin.exists():
        avertissements.append('registre savant introuvable — aucun document marqué savant')
        return set(), set(), {}
    try:
        reg = json.loads(chemin.read_text(encoding='utf-8'))
    except Exception as e:
        avertissements.append(f'registre savant illisible : {e}')
        return set(), set(), {}
    ids = {str(x) for x in reg.get('hand', [])}
    llm = reg.get('llm', {})
    if isinstance(llm, dict):
        ids |= {str(k) for k in llm}
    else:
        ids |= {str(x) for x in llm}
    # sous-registres IA-2 / IA-3 (ids qualifiés « livre/docId ») — qual marque
    # la traduction savante, carte_ia alimente le badge « Par IA-x » des pages
    # (visibilité de l'agent producteur, demande utilisateur R777).
    qual = set()
    carte_ia = {}
    ia2 = depot / 'scripts-ia2' / 'savant-registry-ia2.json'
    if ia2.exists():
        try:
            reg2 = json.loads(ia2.read_text(encoding='utf-8'))
            bruts = [str(x) for x in reg2.get('hand', [])]
            llm2 = reg2.get('llm', {})
            bruts += [str(k) for k in llm2] if isinstance(llm2, dict) else [str(x) for x in llm2]
            for brut in bruts:
                brut = brut.strip()
                if '/' in brut:
                    qual.add(brut)
                    carte_ia[brut] = 'IA-2'
        except Exception as e:
            avertissements.append(f'registre IA-2 illisible : {e}')
    ia3 = depot / 'scripts-ia3' / 'savant-registry-ia3.json'
    if ia3.exists():
        try:
            reg3 = json.loads(ia3.read_text(encoding='utf-8'))
            bruts3 = [str(x) for x in reg3.get('hand', [])]
            llm3 = reg3.get('llm', {})
            bruts3 += [str(k) for k in llm3] if isinstance(llm3, dict) else [str(x) for x in llm3]
            for brut in bruts3:
                brut = brut.strip()
                if '/' in brut:
                    qual.add(brut)
                    carte_ia[brut] = 'IA-3'
        except Exception as e:
            avertissements.append(f'registre IA-3 illisible : {e}')
    miroir = depot / 'savant-registry.json'
    if miroir.exists() and miroir.resolve() != chemin.resolve():
        try:
            if miroir.read_bytes() != chemin.read_bytes():
                avertissements.append('miroir racine savant-registry.json divergent '
                                      'du registre scripts-translate (qui fait foi)')
        except Exception:
            pass
    return ids, qual, carte_ia


def charger_commentaires(depot, avertissements):
    """Commentaires pédagogiques (mission « leçon + commentaire »).
    Un fichier par livre : content/commentaires/<slug>.json de la forme
    {"livre": "<slug>", "commentaires": {"<docId>": {...}}}. Le lien se fait
    par docId (et par « introduction » pour l'intro) ; les fichiers sont
    indépendants de content/books/ — JAMAIS modifiés : aucun travail
    existant (transcription, traduction savante) n'est effacé ni altéré.
    Champs d'une entrée : auteur, résumé, explication (texte ou liste de
    paragraphes), points (liste), vocabulaire (liste {ar, translit, fr}),
    avertissement — tous optionnels, au moins un requis."""
    rep = depot / 'content' / 'commentaires'
    if not rep.is_dir():
        return {}
    cartes = {}
    for chemin in sorted(rep.glob('*.json')):
        try:
            data = json.loads(chemin.read_text(encoding='utf-8'))
        except Exception as e:
            avertissements.append(f'commentaires {chemin.name} illisible : {e}')
            continue
        if not isinstance(data, dict):
            avertissements.append(f'commentaires {chemin.name} : objet attendu à la racine')
            continue
        slug = str(data.get('livre') or chemin.stem)
        entrees = data.get('commentaires')
        if not isinstance(entrees, dict):
            avertissements.append(f'commentaires {chemin.name} : « commentaires » doit être un objet')
            continue
        carte = cartes.setdefault(slug, {})
        for did, comm in entrees.items():
            if isinstance(comm, dict) and any(
                    comm.get(k) for k in ('resume', 'explication', 'points', 'vocabulaire', 'notes')):
                carte[str(did)] = comm
            else:
                avertissements.append(f'commentaires {chemin.name} : entrée « {did} » vide — ignorée')
    return cartes


def balise_ar(t):
    """Enrobe chaque segment arabe (lettre à lettre, marques et espaces
    internes comprises) dans <span dir="rtl" lang="ar"> — convention du
    corpus : 0 caractère arabe hors balise RTL. À appliquer APRÈS esc()."""
    motif = (r'([\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFDFA\uFE70-\uFEFF]'
             r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFDFA\uFE70-\uFEFF'
             r'\u0640\u064B-\u065F\u0670\u06D6-\u06ED\u060C\u061B\u061F\s]*'
             r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFDFA\uFE70-\uFEFF]'
             r'|[\uFDFA])')
    return re.sub(motif, lambda m: '<span dir="rtl" lang="ar">' + m.group(0) + '</span>', t)


def enrober_fdqa(html):
    """Enrobe les ﷺ nus (hors de toute balise RTL existante) dans un span
    RTL — au rendu seulement : dans le flux français, la ligature tombe
    sinon dans la police latine (taille et baseline faussées). Le htmlFr
    des sources n'est jamais altéré."""
    html = uniformiser_lettres(html)
    if '\ufdfa' not in html:
        return html
    morceaux, dernier, n = [], 0, 0
    for m in re.finditer('\ufdfa', html):
        p = html.rfind('<span dir="rtl"', 0, m.start())
        if p != -1 and html.find('</span>', p, m.start()) == -1:
            continue                    # déjà sous balise RTL
        morceaux.append(html[dernier:m.start()])
        morceaux.append('<span dir="rtl" lang="ar">\ufdfa</span>')
        dernier = m.end()
        n += 1
    if not n:
        return html
    morceaux.append(html[dernier:])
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
    """Uniformise la transcription sur le tableau du site, au rendu :
    ǧ→j, ḫ→kh, š→sh, ġ→gh, ḏ→dh (et capitales) plus les mots à « ch ».
    Sûr sur du texte français : ces lettres n'existent pas en français."""
    for a, b in _LETTRES_VERS_TABLE:
        if a in t:
            t = t.replace(a, b)
    for a, b in _MOTS_CH:
        t = re.sub(r'\b' + a + r'\b', b, t)
        t = re.sub(r'\b' + a.capitalize() + r'\b', b.capitalize(), t)
    return t


def texte_commentaire_index(comm):
    """Texte plain d'un commentaire pédagogique pour l'index de recherche.
    Consignée à R721 (« LIMITES ») et réalisée à R722 : le contenu de شرح الدرس
    devient cherchable — resume, explication, points et vocabulaire (ar,
    translit, fr). N'invente rien : les champs sont rendus tels quels, en
    texte plain. Appelé seulement quand les commentaires sont affichés
    (MODE_COMM != 'lecon') pour garder index et pages synchrones."""
    if not comm:
        return ''
    morceaux = []
    if comm.get('resume'):
        morceaux.append(comm['resume'])
    exp = comm.get('explication')
    if isinstance(exp, str):
        morceaux.append(exp)
    elif exp:
        morceaux.extend(x for x in exp if x)
    morceaux.extend(x for x in (comm.get('points') or []) if x)
    for n in (comm.get('notes') or []):
        if isinstance(n, dict) and n.get('note'):
            morceaux.append(n['note'])
    for v in (comm.get('vocabulaire') or []):
        for cle in ('ar', 'translit', 'fr'):
            if v.get(cle):
                morceaux.append(v[cle])
    return texte_plain(uniformiser_lettres(' '.join(morceaux)))


# Types de notes pédagogiques : libellé + classe CSS de la pastille.
TYPES_NOTE = {
    'def': ('Contenu', 't-def'),
    'regle': ('Règle / position', 't-regle'),
    'debat': ('Débat d’école', 't-debat'),
    'attention': ('Piège / attention', 't-attention'),
    'methode': ('Méthode de travail', 't-methode'),
    'langue': ('Langue / approfondissement', 't-langue'),
}
_MOTS_TYPE = (
    ('debat', ('débat', 'selon les avis', 'les écoles', 'diverg', 'contrariété',
               'dissension', 'se discute', 'on discute', 'polémique')),
    ('attention', ('attention', 'piège', 'ne pas confondre', 'gare', 'éviter',
                   'risque', 'erreur fréquente', 'prudence')),
    ('methode', ('méthode', 's’exercer', 'exercice', 'en classe', 'protocole',
                 'démarche', 'entraînement', 'façon de', 'habitude')),
    ('langue', ('étymologie', 'vocable', 'onomastique', 'glose', 'lexique',
                'dérivé', 'traduction littérale', 'le terme')),
    ('regle', ('règle', 'condition', 'principe', 'la doctrine', 'position de',
               'on retiendra')),
    ('def', ('définition', 'signifie', 'désigne', 'c’est-à-dire', 'c’est le',
             'c’est la')),
)


def type_de_note(texte, type=None):
    """Type d’une note : champ « type » explicite s’il est valide, sinon
    déduction par mots-clés — repli « def » (contenu)."""
    t = str(type or '').strip().lower()
    if t in TYPES_NOTE:
        return t
    bas = texte.lower()
    for cle, mots in _MOTS_TYPE:
        if any(m in bas for m in mots):
            return cle
    return 'def'


def _notes_utiles(comm):
    """Notes exploitables d’un commentaire ({cible, note, type})."""
    return [n for n in (comm.get('notes') or [])
            if isinstance(n, dict) and str(n.get('note') or '').strip()]


_LATIN = r'[A-Za-z\u00C0-\u024F\u1E00-\u1EFF]'
_RE_GLUE = re.compile(r'(' + _LATIN + r')\.([A-Z\u00C0-\u00DE\u0100-\u024F\u1E00-\u1EFF])')
_RE_PONCT = re.compile(r'(' + _LATIN + r')([;:])(?!/)')


def poser_espaces_phrases(html):
    """Z2-103 v2, espaces de phrase (rendu seulement, sources intouchées) :
    a. phrases collées par la chaîne de traduction — « mot.Mot » →
       « mot. Mot » (20 746 occurrences relevées dans le corpus ; les
       abréviations b., H., cf., p. suivies d'une capitale y gagnent
       elles aussi l'espace réglementaire) ;
    b. ponctuation double collée — « mot; » « mot: » → espace fine
       insécable avant, espace après (garde-fous : lettre latine
       avant, jamais un chiffre — horaires 12:30 et ratios 3:1
       intouchés —, jamais « // » — URL intouchées ; l'écriture
       arabe, hors classe latine, n'est jamais altérée)."""
    html = _RE_GLUE.sub(lambda m: f'{m.group(1)}. {m.group(2)}', html)
    html = _RE_PONCT.sub(lambda m: f'{m.group(1)}\u202f{m.group(2)} ', html)
    return html


_RE_LETTRINE = re.compile(r'(</h2>\s*<p[^>]*>)\s*([A-Za-zÀ-ÖØ-öø-ÿŒœ])')


def poser_lettrines(html):
    """Z2-103, lettrines d'édition : la première lettre du premier
    paragraphe qui suit un intertitre h2 devient une lettrine flottante
    (span .lettrine, or, 2,9 lignes). Posée au rendu seulement — le
    htmlFr source n'est jamais altéré. Les paragraphes commençant par
    une citation «, une initiale non latine ou une balise restent
    intouchés."""
    return _RE_LETTRINE.sub(lambda m: f'{m.group(1)}<span class="lettrine">{m.group(2)}</span>', html)


# ---------------------------------------------------------------------------
# Z2-105 — « mise en page des leçons » : structure éditoriale posée au rendu.
# Mandat utilisateur : « la mise en page des leçons est nul de chez nul …
# fais un truc premium, augmente ton niveau ». Le htmlFr / htmlAr des sources
# n'est JAMAIS altéré ; la structure est reconstruite au rendu à partir des
# conventions d'écriture du corpus :
#   · <p><strong>Rubrique :</strong> suite…  → intertitre h2/h3 + paragraphes ;
#   · énumérations « 1) … ; 2) … » posées en un seul pavé → liste .enum ;
#   · suites de textes « ; M#### (…) : … » → cartes .matn-item ;
#   · citations « … » longues → bloc .citat ; numéros M#### → .num-mutun ;
#   · chapeaux de production (source/scans/OCR, réserves) → bloc <details>
#     replié en fin d'article — plus aucun jargon de fabrication en tête,
#     et les méta/OG descriptions commencent par la leçon elle-même.
# Intégrité : le texte plan de chaque bloc est comparé avant/après. Zéro
# suppression de contenu — les marqueurs « N) » sont conservés (enveloppés) ;
# la seule soustraction tolérée est le deux-points final d'une rubrique
# absorbé par l'intertitre (typographie d'édition, comptabilisé au rapport).
# Toute autre divergence lève une erreur de build.
# ---------------------------------------------------------------------------

_Z105 = {'rubriques': 0, 'deux_points': 0, 'listes': 0, 'items_enum': 0,
         'cartes_matn': 0, 'citations': 0, 'numeros': 0, 'notes_prod': 0}

_CONTENEURS_Z105 = {'div', 'table', 'ul', 'ol', 'dl', 'blockquote', 'details',
                    'section', 'aside', 'figure', 'li', 'td', 'th', 'pre', 'tr',
                    'thead', 'tbody'}
_VOID_Z105 = {'br', 'img', 'hr', 'meta', 'link', 'input', 'source', 'wbr', 'col'}
_RE_TAG_Z105 = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)[^>]*?(/?)>')
_RE_COURUN_Z105 = re.compile(r'<[^>]+>|[^<]+')
_RE_LABEL_Z105 = re.compile(r'^<strong>([^<]{2,180}?)</strong>(.*)$', re.S | re.I)
_RE_COLON_FIN_Z105 = re.compile(r'[\s\u202f\u00a0]*:$')
_RE_NOTE_PROD_FR = ('Texte transcrit du manuel', 'Réserves de transcription')


def _blocs_p_racine(html):
    """Spans (début, fin) des <p> de premier niveau — hors conteneurs.
    La mise en page ne touche jamais le contenu imbriqué (matn-box,
    intro-arabe, bandeaux, tables, cartes de notes…)."""
    resultats, profondeur, p_ouvert = [], 0, None
    for m in _RE_TAG_Z105.finditer(html):
        fermante, balise, autonome = m.group(1), m.group(2).lower(), m.group(3)
        if balise != 'p' and balise not in _CONTENEURS_Z105:
            continue
        if autonome:
            continue
        if fermante:
            if balise == 'p':
                if p_ouvert is not None and profondeur == 0:
                    resultats.append((p_ouvert, m.end()))
                    p_ouvert = None
            elif profondeur > 0:
                profondeur -= 1
        else:
            if balise == 'p':
                if p_ouvert is None and profondeur == 0:
                    p_ouvert = m.start()
            else:
                if p_ouvert is not None:
                    p_ouvert = None          # <p> contenant un bloc : on n'y touche pas
                profondeur += 1
    return resultats


def _carte_texte_z105(frag):
    """(texte plan concaténé, segments hors balises) — pour poser des balises
    à des positions texte sans jamais scindre une balise."""
    texte, segments, curseur = [], [], 0
    for m in _RE_COURUN_Z105.finditer(frag):
        if m.group(0)[0] == '<':
            continue
        debut = curseur
        texte.append(m.group(0))
        curseur += len(m.group(0))
        segments.append((debut, curseur, m.start(), m.end()))
    return ''.join(texte), segments


def _texte_plan_z105(frag):
    """Texte plan compacté — l'invariant d'intégrité du transformateur."""
    return re.sub(r'\s+', ' ', html_mod.unescape(re.sub(r'<[^>]+>', '', frag))).strip()


def _pos_html(segments, pos_texte):
    """Position html d'un offset texte. Aux frontières de segments (pos ==
    fin d'un run), la position appartient au run SUIVANT — renvoyer sa borne
    html d'entrée (après les balises), jamais la sortie du run précédent
    (avant les balises) : c'est ce qui éparpillait les jetons à cheval sur
    deux cartes."""
    for dt, ft, dh, _fh in segments:
        if dt <= pos_texte < ft:
            return dh + (pos_texte - dt)
    for dt, ft, _dh, fh in reversed(segments):
        if pos_texte == ft:
            return fh
    return None


def _html_equilibre(frag):
    """Vrai si toutes les balises du fragment sont fermées (garde-fou des
    découpes : un fragment déséquilibré fait renoncer la transformation)."""
    pile = []
    for m in _RE_TAG_Z105.finditer(frag):
        fermante, balise, autonome = m.group(1), m.group(2).lower(), m.group(3)
        if autonome or balise in _VOID_Z105:
            continue
        if fermante:
            if not pile or pile[-1] != balise:
                return False
            pile.pop()
        else:
            pile.append(balise)
    return not pile


def _genre_note_prod(texte):
    """Reconnaissance des chapeaux de fabrication (jamais du contenu du livre)."""
    for prefixe in _RE_NOTE_PROD_FR:
        if texte.startswith(prefixe):
            return 'fr'
    t = texte.lstrip()
    if t.startswith('\u0627\u0644\u0646\u0635') and 'منقول' in t[:40]:
        return 'ar'
    return None


def _extraire_notes_production(html):
    """Chapeaux de production retirés du flux de lecture, repliés dans un
    bloc <details> en fin d'article. Texte intégralement conservé."""
    sortis = []
    for debut, fin in _blocs_p_racine(html):
        bloc = html[debut:fin]
        t = _texte_plan_z105(bloc)
        if _genre_note_prod(t):
            sortis.append((debut, fin, bloc))
    if not sortis:
        return html, ''
    for debut, fin, _bloc in reversed(sortis):
        html = html[:debut] + html[fin:]
    corps = '\n'.join(b for _d, _f, b in reversed(sortis))
    resume = ('ملاحظات النقل — المصدر والمنهج والتحفظات'
              if any(_genre_note_prod(_texte_plan_z105(b)) == 'ar' for _d, _f, b in sortis)
              else 'Notes de transcription — source, méthode et réserves')
    _Z105['notes_prod'] += len(sortis)
    bloc_details = (f'<details class="note-production"><summary>{resume}</summary>'
                    f'<div class="note-corps">{corps}</div></details>')
    return html, bloc_details


def _convertir_label(inner):
    """<p><strong>Rubrique :</strong> suite</p> → (intertitre html, reste html).
    h3 si la rubrique est numérotée (« 1.Sa définition »), h2 sinon. Le
    deux-points final — seul caractère soustrait — est comptabilisé."""
    m = _RE_LABEL_Z105.match(inner)
    if not m:
        return None
    label, rest = m.group(1), m.group(2)
    label_txt = _texte_plan_z105(label)
    if not (3 <= len(label_txt) <= 180):
        return None
    colon_interieur = bool(_RE_COLON_FIN_Z105.search(label))
    colon_exterieur = not colon_interieur and bool(re.match(r'^[\s\u202f\u00a0]*:', rest))
    if not (colon_interieur or colon_exterieur):
        return None
    if colon_interieur:
        label_propre = _RE_COLON_FIN_Z105.sub('', label)
        # l'espacement après le strong est conservé tel quel — le
        # réassemblage doit être exact au blanc près (invariant du plan)
    else:
        label_propre = label
        rest = re.sub(r'^[\s\u202f\u00a0]*:', '', rest, count=1)
    niveau = 'h3' if re.match(r'^\d', label_txt) else 'h2'
    intertitre = f'<{niveau} class="rubrique">{label_propre}</{niveau}>'
    _Z105['rubriques'] += 1
    _Z105['deux_points'] += 1
    return intertitre, rest


_RE_FRONT_ENUM_Z105 = re.compile(r'(?:^|[;.:]\s*)\s*(\d{1,2}\))(\s+)')

def _decouper_enum(inner):
    """Énumération « 1) … ; 2) … » en un seul pavé → (préambule, liste html).
    Les marqueurs « N) » sont CONSERVÉS (enveloppés .marque-enum) — zéro
    suppression de texte. Renonce au moindre déséquilibre de balises ou de
    guillemets."""
    texte, segments = _carte_texte_z105(inner)
    if len(texte) < 350:
        return None
    marques = []
    for m in _RE_FRONT_ENUM_Z105.finditer(texte):
        d, f, c = m.start(1), m.end(1), m.end(2)
        # Garde-fou anti-faux positif : un marqueur d'énumération ne s'ouvre
        # jamais dans une parenthèse restée ouverte (références de versets
        # « (33: 23) », sigles, parenthèses du savant…).
        ouvrante = texte.rfind('(', 0, d)
        if ouvrante != -1 and texte.find(')', ouvrante, d) == -1:
            continue
        marques.append((d, f, c))
    if len(marques) < 2:
        return None
    pos = [(_pos_html(segments, d), _pos_html(segments, f), _pos_html(segments, c))
           for d, f, c in marques]
    if any(p is None for triple in pos for p in triple):
        return None
    items = []
    for i, (_dm, _fm, cm) in enumerate(pos):
        fin = pos[i + 1][0] if i + 1 < len(pos) else len(inner)
        corps = inner[cm:fin]
        t = _texte_plan_z105(corps)
        if len(t) < 30 or t.count('«') != t.count('»') or not _html_equilibre(corps):
            return None
        items.append((inner[pos[i][0]:pos[i][1]], corps))
    prelude = inner[:pos[0][0]]
    if prelude.strip():
        t = _texte_plan_z105(prelude)
        if t.count('«') != t.count('»') or not _html_equilibre(prelude):
            return None
    else:
        prelude = ''
    liste = '<ol class="enum">' + ''.join(
        f'<li><span class="marque-enum">{marque}</span> {corps}</li>'
        for marque, corps in items) + '</ol>'
    _Z105['listes'] += 1
    _Z105['items_enum'] += len(items)
    if prelude:
        return f'<p class="enum-prelude">{prelude}</p>' + liste
    return liste


_RE_FRONT_MATN_Z105 = re.compile(r'[;]\s*(?=M\s?\d{4}\b)')

def _decouper_matn(inner):
    """Suite de textes « ; M#### (…) : … » en un seul pavé → cartes .matn-item.
    Le texte est intégralement conservé ; les numéros seront chiffrés (.num-mutun)
    par _poser_numeros."""
    texte, segments = _carte_texte_z105(inner)
    if len(texte) < 600:
        return None
    frontieres = [_pos_html(segments, m.end()) for m in _RE_FRONT_MATN_Z105.finditer(texte)]
    if not frontieres or any(p is None for p in frontieres):
        return None
    morceaux = []
    bornes = [0] + frontieres + [len(inner)]
    for i in range(len(bornes) - 1):
        morceau = inner[bornes[i]:bornes[i + 1]]
        t = _texte_plan_z105(morceau)
        if len(t) < 30 or t.count('«') != t.count('»') or not _html_equilibre(morceau):
            return None
        morceaux.append(morceau)
    if len(morceaux) < 2:
        return None
    _Z105['cartes_matn'] += len(morceaux)
    return ('<div class="suite-matn">'
            + ''.join(f'<p class="matn-item">{m}</p>' for m in morceaux)
            + '</div>')


_RE_NUMEROS_Z105 = re.compile(r'\bM\s?(\d{4})\b')

def _poser_numeros(frag):
    """M#### → <span class="num-mutun">M####</span> (texte inchangé)."""
    if not _RE_NUMEROS_Z105.search(frag):
        return frag
    texte, segments = _carte_texte_z105(frag)
    if not _RE_NUMEROS_Z105.search(texte):
        return frag
    sorties, dernier_html = [], 0
    for m in _RE_NUMEROS_Z105.finditer(texte):
        p = _pos_html(segments, m.start())
        q = _pos_html(segments, m.end())
        if p is None or q is None:
            continue
        sorties.append(frag[dernier_html:p])
        sorties.append(f'<span class="num-mutun">{frag[p:q]}</span>')
        dernier_html = q
    sorties.append(frag[dernier_html:])
    sorti = ''.join(sorties)
    # auto-contrôle : chaque jeton posé contient exactement son numéro
    for m in re.finditer(r'<span class="num-mutun">([^<]*)</span>', sorti):
        if not re.fullmatch(r'M\s?\d{4}', m.group(1)):
            raise AssertionError(f'Z2-105 jeton éparpillé : « {m.group(1)[:40]} »')
    _Z105['numeros'] += len(re.findall(r'<span class="num-mutun">', sorti))
    return sorti


def _enrober_citations(frag):
    """Citations « … » longues (≥ 240 caractères, externes uniquement) →
    bloc .citat — guillemets et texte conservés, seule une enveloppe s'ajoute."""
    texte, segments = _carte_texte_z105(frag)
    if texte.count('«') == 0 or texte.count('«') != texte.count('»'):
        return frag
    paires, pile = [], []
    for m in re.finditer('«|»', texte):
        if m.group(0) == '«':
            pile.append(m.start())
        else:
            if not pile:
                return frag
            paires.append((pile.pop(), m.end()))
    if pile:
        return frag
    externes = [(d, f) for d, f in paires
                if not any(d2 < d and f < f2 for d2, f2 in paires)]
    cibles = [(d, f) for d, f in externes
              if f - d >= 240 and (f - d) <= .85 * len(texte)]
    if not cibles:
        return frag
    for d, f in sorted(cibles, reverse=True):
        pd = _pos_html(segments, d)
        pf = _pos_html(segments, f)
        if pd is None or pf is None:
            return frag
        essai = frag[:pf] + '</span>' + frag[pf:]
        essai = essai[:pd] + '<span class="citat">' + essai[pd:]
        if not _html_equilibre(essai):
            return frag          # l'enveloppe croiserais une balise bloc : on renonce
        frag = essai
    _Z105['citations'] += len(cibles)
    return frag


def _traiter_paragraphe(bloc, arabe=False):
    """Transformations d'un <p> racine : rubrique, énumération, suite de
    textes, citations, numéros. Renvoie le html de remplacement ou None."""
    m = re.match(r'<p([^>]*)>(.*)</p>\s*$', bloc, re.S | re.I)
    if not m:
        return None
    inner0 = m.group(2)
    if not _texte_plan_z105(inner0):
        return None
    intertitre = ''
    inner = inner0
    if not arabe:
        conv = _convertir_label(inner)
        if conv:
            intertitre, inner = conv
    sortie = None
    if not arabe and inner:
        sortie = _decouper_enum(inner)
    if sortie is None and not arabe and inner:
        sortie = _decouper_matn(inner)
    if sortie is None:
        corps = _enrober_citations(_poser_numeros(inner)) if inner else ''
        sortie = f'<p{m.group(1)}>{corps}</p>' if corps else ''
    else:
        sortie = _enrober_citations(_poser_numeros(sortie))
    # jonction intertitre/contenu : l'espace unique de la jonction (les blancs
    # multiples se compactent de toute façon au niveau du plan) — l'intérieur
    # des blocs (items, cartes) reste réassemblé exactement, sans blanc ajouté
    html = (intertitre + ' ' + sortie) if (intertitre and sortie) else (sortie or intertitre)
    # — intégrité : le texte plan ne change pas, sauf le deux-points de
    #   rubrique absorbé par l'intertitre (seule soustraction autorisée) —
    avant = _texte_plan_z105(inner0)
    apres = _texte_plan_z105(html)
    if avant != apres:
        if not intertitre:
            raise AssertionError(
                f'Z2-105 intégrité du texte perdue : « {avant[:60]}… » != « {apres[:60]}… »')
        i = avant.find(':', len(_texte_plan_z105(
            re.search(r'<(h[23])[^>]*>(.*?)</\1>', intertitre, re.S).group(2))))
        if i == -1 or re.sub(r'\s+', ' ', avant[:i] + avant[i + 1:]).strip() != apres:
            raise AssertionError(
                f'Z2-105 soustraction hors deux-points de rubrique : « {avant[:60]}… »')
    return html if html != bloc else None


def miser_en_page(html, arabe=False):
    """Z2-105 — pose la structure éditoriale au rendu. Sources intouchées ;
    chapeaux de production repliés ; rien n'est jamais supprimé du texte."""
    if not html or '<p' not in html.lower():
        return html
    html, bloc_notes = _extraire_notes_production(html)
    for debut, fin in reversed(_blocs_p_racine(html)):
        bloc = html[debut:fin]
        remplace = _traiter_paragraphe(bloc, arabe)
        if remplace:
            html = html[:debut] + remplace + html[fin:]
    if bloc_notes:
        html = html + '\n' + bloc_notes
    return html


def description_lecon(html_fr):
    """160 premiers caractères de la leçon réelle — les chapeaux de production
    (source/scans/OCR) n'entrent jamais dans les méta-descriptions ni OG."""
    for debut, fin in _blocs_p_racine(html_fr):
        t = _texte_plan_z105(html_fr[debut:fin])
        if _genre_note_prod(t):
            continue
        return t[:160].strip()
    return ''


def carte_note_html(note, num=None):
    """Carte de note typée — bulle au padding uniforme des quatre côtés."""
    texte = str(note.get('note') or '').strip()
    if not texte:
        return ''
    cle = type_de_note(texte, note.get('type'))
    libelle, classe = TYPES_NOTE[cle]
    num_html = (f'<span class="num-note">{num}</span>' if num else '')
    return (f'{num_html}<span class="type {classe}">{libelle}</span>'
            f'<span class="note-txt">{enrober_fdqa(balise_ar(esc(texte)))}</span>')


def marqueur_note_html(note):
    """Marqueur ✦ ancré dans le texte + carte pliable (motif Tufte-CSS :
    label + case à cocher + note en marge ; pliable sur tous les écrans)."""
    carte = carte_note_html(note)
    if not carte:
        return ''
    return ('<label class="ancre-comm"><input type="checkbox" '
            'aria-label="Ouvrir le commentaire au passage ciblé">'
            '<span class="num" aria-hidden="true"></span>'
            f'<span class="note"><span class="carte-note">{carte}</span></span></label>')


_RE_BLOC = re.compile(r'<(p|h[1-6]|li|blockquote)([^>]*)>(.*?)</\1\s*>', re.S | re.I)


def _txt_norm(texte):
    """Texte de comparaison : balises retirées, entités décodées, ﷺ retiré
    (présent ou non de part et d’autre), apostrophes unifiées, espaces
    compactés — la cible doit matcher malgré ces variations de surface."""
    t = texte_plain(texte)
    t = t.replace('\ufdfa', '').replace('\u00a0', ' ').replace("'", '’')
    return re.sub(r'\s+', ' ', t).strip()


# Étiquettes thématiques d’écriture (cibles courtes) → tokens de rubrique :
# les noms de rubriques varient selon les livres (al-istithmār, al-istikhlāṣ
# al-athar, glose arabe au milieu du titre…) ; on score les titres sur les
# tokens de l’alias et on garde le titre le mieux doté (le plus tôt en cas
# d’égalité). Clés normalisées par _norm_translit.
_ALIAS_ETIQUETTES = {
    'analyse': ('fiqh', 'hadith', 'tahlil', 'analyse', 'explication'),
    'textes': ('textes', 'texte'),
    'le texte': ('texte', 'textes'),
    'istithmar': ('istithmar', 'exploitation', 'athar'),
    'investissement': ('istithmar', 'exploitation', 'athar'),
    'tamhid': ('tamhid', 'ouverture'),
    'glossaire': ('glossaire', 'glose', 'charh'),
    'objectifs': ('objectifs', 'ahdaf'),
    'evaluation': ('evaluation', 'taqwim'),
    'resume': ('resume', 'istikhlam', 'mudamin'),
}
# termes trop courants pour ancrer une note par recouvrement (passe 4)
_TOKENS_CREUX = {'dieu', 'allah', 'prophete', 'cours', 'lecon', 'texte',
                 'textes', 'hadith', 'verset', 'versets', 'manuel', 'livre'}


def _norm_translit(t):
    """Normalisation « translittération » : minuscules, voyelles longues et
    diacritiques latins retirés (istithmār → istithmar), séparateurs ʿ ʾ
    neutralisés — pour retrouver une étiquette de rubrique dans les titres."""
    import unicodedata
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if not unicodedata.category(c).startswith('M'))
    for c in ('ʿ', 'ʾ', '\u02bc', '\u02bd', '\'', '-', '_', '—', '–', '’'):
        t = t.replace(c, ' ')
    return re.sub(r'\s+', ' ', t).strip()


def ancrer_notes(html_fr, comm):
    """Insère les marqueurs ✦ des notes dans le texte, à la FIN du premier
    bloc (p, h1-h6, li, blockquote) contenant la cible — sans rien changer
    d’autre du htmlFr. Trois passes : cible entière ; plus longue fenêtre
    d’au moins 6 mots consécutifs ; étiquette courte (≤ 3 mots, p. ex.
    « istithmar ») retrouvée dans un TITRE de rubrique malgré les voyelles
    longues de la translittération. Renvoie (html marqué, notes sans ancre)."""
    notes = _notes_utiles(comm)
    corres, restantes = [], []
    blocs = list(_RE_BLOC.finditer(html_fr))
    normes = [_txt_norm(m.group(0)) for m in blocs]
    titres = [i for i, m in enumerate(blocs) if m.group(1).lower().startswith('h')]
    normes_translit = [_norm_translit(t) for t in normes]

    def trouver(cible_norm):
        if not cible_norm:
            return None
        for i, t in enumerate(normes):
            if cible_norm in t:
                return i
        mots = cible_norm.split()
        for taille in range(len(mots), 5, -1):        # ≥ 6 mots
            for debut in range(0, len(mots) - taille + 1):
                fenetre = ' '.join(mots[debut:debut + taille])
                for i, t in enumerate(normes):
                    if fenetre in t:
                        return i
        if len(mots) <= 3:                            # étiquette de rubrique
            cle = _norm_translit(cible_norm)
            alias = _ALIAS_ETIQUETTES.get(cle)
            if alias:
                alias = tuple(_norm_translit(a) for a in alias)
                meilleur, record = None, 0
                for i in titres:                      # titre le mieux doté
                    compte = sum(1 for a in alias if a in normes_translit[i])
                    if compte > record:
                        meilleur, record = i, compte
                if meilleur is not None:
                    return meilleur
            if cle:
                for i in titres:                      # recherche directe
                    if cle in normes_translit[i]:
                        return i
                for i, t in enumerate(normes_translit):
                    if cle in t:
                        return i
        # passe 4 : cible paraphrasée — recouvrement de tokens distinctifs
        # (≥ 2 mots significatifs, ou la moitié si peu de mots) sur le texte
        # des blocs ; les termes trop courants ne comptent pas.
        tokens = [m for m in re.split(r'[\s()«»,;:’]+', cible_norm)
                  if len(m) >= 4 and _norm_translit(m) not in _TOKENS_CREUX
                  and len(_norm_translit(m)) >= 4]
        if tokens:
            seuil = max(2, (len(tokens) + 1) // 2)
            meilleur, record = None, 0
            for i, t in enumerate(normes):
                compte = sum(1 for m in tokens if m in t)
                if compte > record:
                    meilleur, record = i, compte
            if meilleur is not None and record >= seuil:
                return meilleur
        return None

    for note in notes:
        idx = trouver(_txt_norm(str(note.get('cible') or '')))
        if idx is None:
            restantes.append(note)
        else:
            m = blocs[idx]
            corres.append((m.start() + m.group(0).rfind('<'), note))
    corres.sort(key=lambda paire: paire[0])  # ordre de lecture du texte
    morceaux, dernier = [], 0
    for pos, note in corres:
        morceaux.append(html_fr[dernier:pos])
        morceaux.append(marqueur_note_html(note))
        dernier = pos
    morceaux.append(html_fr[dernier:])
    return ''.join(morceaux), restantes


CSS_COMM = """<style>
/* ============================================================
   Z98 — Appareil de commentaire refondu (audit mise en page).
   Géométrie : la mesure de lecture des leçons commentées = celle
   des leçons simples (656px) ; le rail 20rem est un débord du
   contenu, jamais une soustraction au texte. Notes fermées par
   défaut (✦→1,2,3 numérotées en compteur CSS), cartes reliées à
   leur ancre par la même numérotation. Registre typographique
   d'édition savante : petites capitales, pas d'emoji.
   ============================================================ */
.essentiel-comm{display:flex;flex-wrap:wrap;gap:.8rem;align-items:flex-start;
  background:linear-gradient(135deg,var(--carte-2),var(--carte));border:1px solid var(--ligne);
  border-inline-start:5px solid var(--olive);border-radius:10px;
  padding:.9rem 1rem;margin:1.2rem 0}
.essentiel-comm .puce{font-size:1.3rem;line-height:1;color:var(--olive-f)}
.essentiel-comm .texte{flex:1 1 24ch}
.essentiel-comm .texte strong{color:var(--olive-f);display:block;margin-bottom:.1rem}
.essentiel-comm .texte p{margin:.2rem 0;font-size:.98rem}
.essentiel-comm .compte{font-size:.75rem;font-weight:700;color:var(--olive-f);
  background:var(--carte);border:1px solid var(--ligne);border-radius:999px;
  padding:.15rem .7rem;white-space:nowrap;align-self:center}

/* — ancre numérotée dans le texte + note pliable — */
article.avec-notes{counter-reset:note-com}
.contenu :is(h1,h2,h3,h4,p,blockquote,ul,ol,li){position:relative}
article.avec-notes :is(p,h1,h2,h3,h4,h5,h6,li,blockquote){position:relative}
.ancre-comm{white-space:nowrap;cursor:pointer;counter-increment:note-com}
.ancre-comm > input{position:absolute;opacity:0;pointer-events:none}
.ancre-comm .num{display:inline-flex;align-items:center;justify-content:center;
  min-width:1.3em;height:1.3em;margin:0 .18em;border-radius:50%;
  background:var(--or-p);color:#7a5a17;border:1px solid var(--or);
  font-size:.72em;font-weight:800;vertical-align:super}
.ancre-comm .num::before{content:counter(note-com)}
.ancre-comm > input:checked ~ .num{background:var(--or-f);color:#fffdf6;border-color:var(--or-f)}
.ancre-comm > input:focus-visible ~ .num{outline:2px solid var(--or);outline-offset:2px}
.ancre-comm .note{display:none;white-space:normal}
@media (max-width:1059px){
  .ancre-comm > input:checked ~ .note{display:block;margin:.5rem 0}
  .ancre-comm > input:checked ~ .note .carte-note{border-inline-start:4px solid var(--or)}
}
@media (min-width:1060px){
  main.lecture.avec-notes{max-width:1240px}
  .contenu.avec-notes{max-width:1080px;--marge-comm:20rem;padding-inline-end:var(--marge-comm)}
  .ancre-comm > input:checked ~ .note{display:block;position:absolute;z-index:2;
    inset-inline-start:calc(100% + 1.4rem);width:calc(var(--marge-comm) - 2.2rem);
    font-size:.84rem;line-height:1.55}
}

/* — carte de note typée : pastille numérotée + étiquette en petites caps — */
.carte-note{display:block;background:var(--carte);border:1px solid var(--ligne);
  border-radius:10px;padding:.8rem .95rem;box-shadow:0 1px 3px rgba(60,50,30,.08)}
.ancre-comm .note .carte-note::before{content:counter(note-com);
  display:inline-flex;align-items:center;justify-content:center;
  min-width:1.55em;height:1.55em;margin-inline-end:.5rem;border-radius:50%;
  background:var(--or-f);color:#fffdf6;font-size:.82rem;font-weight:800;
  vertical-align:middle}
.carte-note .type{font-size:.68rem;font-weight:800;letter-spacing:.07em;
  text-transform:uppercase;
  display:inline-flex;align-items:center;gap:.3rem;padding:.2rem .6rem;
  border-radius:999px;margin:0 0 .5rem;vertical-align:middle}
.t-def{background:#e7ebf3;color:#3f4d6b}
.t-regle{background:#eef1e4;color:#3c4818}
.t-debat{background:#f7e6dd;color:#8c4212}
.t-attention{background:#fbeaea;color:#a33a3a}
.t-methode{background:#eef4ee;color:#3f7a46}
.t-langue{background:var(--or-p);color:#7a5a17}
.carte-note .note-txt{display:block;margin:0;line-height:1.55}
.carte-note .num-note{display:inline-block;font-size:.75rem;font-weight:800;
  color:var(--or-f);margin-inline-end:.4rem}

/* — bloc de fin : à retenir, notes libres, explication, vocabulaire —
   séparé du texte par un filet à accent doré, comme une fin de
   chapitre d'édition savante. */
.commentaire{margin:1.6rem 0 0}
.comm-fin{margin:2.4rem 0 0;display:grid;gap:1.2rem;position:relative;
  border-top:1px solid var(--ligne-2);padding-top:1.4rem}
.comm-fin::before{content:"";position:absolute;top:-2px;inset-inline-start:0;
  width:104px;height:3px;border-radius:2px;background:var(--or)}
.comm-fin h3{margin:0 0 .4rem;font-size:.78rem;text-transform:uppercase;
  letter-spacing:.09em;color:var(--olive-f);font-weight:800}
.comm-retenir{background:var(--carte-2);border:1px solid var(--ligne);
  border-inline-start:4px solid var(--olive);border-radius:10px;
  padding:1rem 1.2rem;margin:0}
.comm-retenir ul{list-style:none;margin:0;padding:0}
.comm-retenir li{display:flex;gap:.5rem;align-items:baseline;margin:.4rem 0;font-size:.97rem}
.comm-retenir li::before{content:"✓";color:var(--olive);font-weight:800;flex:none}
.comm-retenir li > span{min-width:0}
.comm-notes-libres{display:flex;flex-direction:column;gap:12px;margin:.2rem 0}
.comm-explication{margin:.2rem 0}
.comm-explication p{margin:.5em 0;line-height:1.8}
.comm-vocab{width:100%;border-collapse:collapse;margin:.6rem 0;
  background:var(--carte);border:1px solid var(--ligne)}
.comm-vocab th{background:var(--carte-2);font-size:.68rem;text-transform:uppercase;
  letter-spacing:.08em;color:var(--gris);text-align:start;padding:.55rem .8rem;
  border-bottom:1px solid var(--ligne-2)}
.comm-vocab td{border-top:1px dashed var(--ligne);padding:.5rem .8rem;vertical-align:top}
.comm-vocab tbody tr:first-child td{border-top:0}
.comm-v-ar{font-family:var(--naskh);font-size:1.08rem;white-space:nowrap;color:var(--encre)}
.comm-v-tr{color:var(--encre-2);font-style:italic;white-space:nowrap}
.comm-avert{background:#f6e3d8;border:1px solid #e4c4ae;border-radius:10px;
  padding:.7rem .9rem;font-size:.9rem;color:#7c3a12;margin:0}
.comm-sig{font-size:.75rem;color:var(--gris);border-top:1px dashed var(--ligne);
  padding-top:.5rem;margin:1rem 0 0}
.comm-sig .comm-ar{margin-inline-start:.4rem}
@media (max-width:640px){
  .comm-vocab{display:block;overflow-x:auto}
}
</style>"""


def bandeau_essentiel_html(comm, n_notes, n_ancrees):
    """Bandeau « L’essentiel » posé au-dessus du texte de la leçon."""
    resume = str(comm.get('resume') or '').strip()
    if not resume:
        return ''
    if n_ancrees:
        badge = f'<span class="compte">{n_ancrees} notes ancrées</span>'
    elif n_notes:
        badge = f'<span class="compte">{n_notes} notes</span>'
    else:
        badge = ''
    return ('<aside class="essentiel-comm"><span class="puce" aria-hidden="true">✦</span>'
            '<div class="texte"><strong>L’essentiel</strong>'
            f'<p>{enrober_fdqa(balise_ar(esc(resume)))}</p></div>{badge}</aside>')


def section_commentaire_html(comm, notes_libres=()):
    """Fin du commentaire, coulée avec la page (R839 : plus aucun onglet
    ni bloc repliable) : à retenir (checklist), notes restées sans ancre
    (cartes libres), explication, vocabulaire et avertissement — chaque
    part se présente comme une section ordinaire de la leçon."""
    if not comm:
        return ''
    parties = []
    points = [str(p).strip() for p in (comm.get('points') or []) if str(p).strip()]
    if points:
        items = ''.join(f'<li><span>{enrober_fdqa(balise_ar(esc(p)))}</span></li>' for p in points)
        parties.append(f'<div class="comm-retenir"><h3>À retenir — {len(points)} '
                       f'{"point" if len(points) == 1 else "points"}</h3>\n'
                       f'<ul class="comm-points">{items}</ul></div>')
    notes_libres = [(num, n) for num, n in notes_libres if n]
    if notes_libres:
        cartes = ''.join(f'<span class="carte-note">{carte_note_html(n, num)}</span>'
                         for num, n in notes_libres)
        parties.append(f'<div class="comm-notes-libres">{cartes}</div>')
    explication = comm.get('explication') or []
    if isinstance(explication, str):
        explication = [explication]
    paragraphes = [enrober_fdqa(balise_ar(esc(str(p)))).strip() for p in explication if str(p).strip()]
    if paragraphes:
        corps = ''.join(f'<p>{p}</p>' for p in paragraphes)
        parties.append(f'<div class="comm-explication">{corps}</div>')
    vocab = [v for v in (comm.get('vocabulaire') or [])
             if isinstance(v, dict) and (str(v.get('ar') or '').strip() or str(v.get('fr') or '').strip())]
    # Z98 : la colonne arabe n'existe que si au moins un terme est en
    # écriture arabe ; un terme latin (fréquent : 43 % des cellules)
    # rejoint la colonne translittération — plus de colonne « arabe »
    # remplie de latin ni de colonne redondante.
    _ar_re = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
    _lignes, _has_ar = [], False
    for v in vocab:
        ar_s = str(v.get('ar') or '').strip()
        tr_s = str(v.get('translit') or '').strip()
        fr_s = str(v.get('fr') or '').strip()
        if _ar_re.search(ar_s):
            _has_ar = True
            _lignes.append((ar_s, tr_s, fr_s))
        else:
            _lignes.append(('', tr_s or ar_s, fr_s))
    if _lignes:
        if _has_ar:
            tete = ('<thead><tr><th scope="col">Terme</th>'
                    '<th scope="col">Translittération</th>'
                    '<th scope="col">Sens</th></tr></thead>')
            corps_v = ''.join(
                f'<tr><td class="comm-v-ar" dir="rtl" lang="ar">{esc(ar)}</td>'
                f'<td class="comm-v-tr">{enrober_fdqa(esc(tr))}</td>'
                f'<td class="comm-v-fr">{enrober_fdqa(balise_ar(esc(fr)))}</td></tr>'
                for ar, tr, fr in _lignes)
        else:
            tete = ('<thead><tr><th scope="col">Terme</th>'
                    '<th scope="col">Sens</th></tr></thead>')
            corps_v = ''.join(
                f'<tr><td class="comm-v-tr">{enrober_fdqa(esc(tr))}</td>'
                f'<td class="comm-v-fr">{enrober_fdqa(balise_ar(esc(fr)))}</td></tr>'
                for _, tr, fr in _lignes)
        parties.append(f'<h3>Vocabulaire</h3>\n'
                       f'<table class="comm-vocab">{tete}<tbody>{corps_v}</tbody></table>')
    avert = str(comm.get('avertissement') or '').strip()
    if avert:
        parties.append(f'<p class="comm-avert">{enrober_fdqa(balise_ar(esc(avert)))}</p>')
    if not parties:
        return ''
    # R839 : fin du commentaire coulée dans la page — aucun onglet, aucun
    # bloc repliable, aucune étiquette « Commentaire pédagogique » ; les
    # parts se lisent comme la suite naturelle de la leçon.
    return (CSS_COMM + '\n<div class="comm-fin" id="commentaire">\n'
            + '\n'.join(parties) + '\n</div>')


SCRIPT_NOTES_MARGE = """<script>
/* Notes pédagogiques en marge : ouvertes par défaut sur grand écran (le ✦
   les replie), empilées sans collision — pliables sur tous les écrans. */
(function(){
  /* Z98 : notes fermées par défaut sur tous les écrans ; le lecteur ouvre
     la note qu'il veut (✦ numéroté), les cartes ouvertes s'empilent sans
     collision dans la marge. */
  var notes = Array.prototype.slice.call(document.querySelectorAll('.ancre-comm .note'));
  function ouvertes(){
    return notes.filter(function(n){
      var inp = n.parentElement.querySelector('input');
      return inp && inp.checked && n.offsetParent && n.getBoundingClientRect().height > 0;
    });
  }
  function disposer(){
    notes.forEach(function(n){ n.style.top = ''; });
    var pile = ouvertes(), precBas = -Infinity;
    pile.forEach(function(n){
      var hautParent = n.offsetParent.getBoundingClientRect().top;
      var r = n.getBoundingClientRect();
      var vaut = Math.max(r.top, precBas + 12);
      n.style.top = Math.round(vaut - hautParent) + 'px';
      precBas = vaut + n.getBoundingClientRect().height;
    });
  }
  disposer();
  addEventListener('load', disposer);
  addEventListener('resize', disposer);
  document.addEventListener('change', function(ev){
    var t = ev.target;
    if (t && t.parentElement && t.parentElement.classList.contains('ancre-comm'))
      requestAnimationFrame(disposer);
  }, true);
  document.addEventListener('toggle', function(ev){
    if (ev.target && ev.target.tagName === 'DETAILS' && ev.target.open)
      requestAnimationFrame(disposer);
  }, true);
})();
</script>"""


def contenu_avec_commentaire(html_fr, comm):
    """Prépare (contenu, bloc de fin, ancrage) d’un document commenté :
    bandeau « L’essentiel » au-dessus du texte, notes ancrées dans le texte
    au passage cible — aucune autre modification du contenu ; le htmlFr des
    fichiers sources n’est JAMAIS altéré, le marquage est ajouté au rendu.
    En mode « commentaire » (la leçon remplacée) ou sans texte à ancrer,
    toutes les notes deviennent des cartes libres du bloc de fin."""
    if not comm:
        return html_fr, '', False
    notes = _notes_utiles(comm)
    if MODE_COMM == 'commentaire' or not notes:
        libres = [(i + 1, n) for i, n in enumerate(notes)]
        html_marque = html_fr
        n_ancrees = 0
    else:
        html_marque, restantes = ancrer_notes(html_fr, comm)
        n_ancrees = len(notes) - len(restantes)
        libres = [(n_ancrees + i + 1, n) for i, n in enumerate(restantes)]
    bandeau = bandeau_essentiel_html(comm, len(notes), n_ancrees)
    # R839 : plus aucun onglet — le bandeau « L'essentiel » s'installe au-
    # dessus du texte ; la fin du commentaire coule avec la page.
    html_final = (bandeau + '\n' if bandeau else '') + html_marque
    bloc = section_commentaire_html(comm, libres)
    if bloc and n_ancrees:
        bloc += '\n' + SCRIPT_NOTES_MARGE
    return html_final, bloc, bool(n_ancrees)


def _ld(objets):
    """Bloc <script type="application/ld+json"> (liste de dicts) ou ''.
    Les chaînes passent par uniformiser_lettres : la transcription des
    métadonnées suit le tableau du site comme le reste du rendu."""
    if not objets:
        return ''
    def uni(o):
        if isinstance(o, str):
            return uniformiser_lettres(o)
        if isinstance(o, list):
            return [uni(x) for x in o]
        if isinstance(o, dict):
            return {k: uni(v) for k, v in o.items()}
        return o
    texte = json.dumps(uni(objets), ensure_ascii=False, separators=(',', ': '),
                       ).replace('<', '\\u003c')
    return '<script type="application/ld+json">' + texte + '</script>'


def _og(titre, description, url, typ='website'):
    balises = ['<meta property="og:site_name" content="Minhaj — المنهاج النموذجي للتعليم العتيق">',
               f'<meta property="og:type" content="{typ}">',
               '<meta property="og:locale" content="fr_FR">',
               f'<meta property="og:title" content="{esc(uniformiser_lettres(titre))}">',
               f'<meta property="og:description" content="{esc(uniformiser_lettres(description))}">',
               # image de partage (audit R713 P2) — fichier og-image.png à la
               # racine publiée, rendu par scripts/generer-og-image.py
               f'<meta property="og:image" content="{BASE_URL}og-image.png">',
               '<meta property="og:image:width" content="1200">',
               '<meta property="og:image:height" content="630">',
               '<meta property="og:image:alt" content="Le المنهاج النموذجي للتعليم العتيق : leçons '
               'transcrites mot à mot en arabe, traduction savante en français">',
               '<meta name="twitter:card" content="summary_large_image">']
    if url:
        balises.append(f'<meta property="og:url" content="{esc(url)}">')
    return '\n'.join(balises)


def _fil_jsonld(segments):
    """BreadcrumbList — segments = [(nom, url|None)] ; dernier sans url."""
    items = []
    for i, (nom, url) in enumerate(segments, 1):
        el = {'@type': 'ListItem', 'position': i, 'name': nom}
        if url:
            el['item'] = url
        items.append(el)
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': items}




def script_sw(rel):
    """Enregistrement du service worker (PWA) — https uniquement (GitHub Pages) ;
    silencieux en file:// où l'API n'existe pas."""
    return ("<script>if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){"
            "window.addEventListener('load',function(){navigator.serviceWorker.register('" + rel
            + "sw.js').catch(function(){});});}</script>")

SCRIPT_SW_RACINE = script_sw('')

def entete(rel, programme_ar):
    return f"""<header class="en-tete"><div class="interieur">
<span class="marque"><a href="{rel}index.html"><span class="arabe" dir="rtl" lang="ar">{programme_ar}</span><span class="sous-marque">Manuels de l’enseignement traditionnel — Maroc</span></a></span>
<span class="liens"><a href="{rel}avancement.html">Avancement</a><a href="{rel}hors-ligne.html">Hors connexion</a><a href="https://github.com/Sounawa/minhaj" target="_blank" rel="noopener">Dépôt GitHub</a></span>
</div></header>"""


def pied(rel, date_fr):
    """Bande ornementale seule — le texte du pied a été retiré (demande
    utilisateur Z2-96 : « le texte en bas de page ne sert à rien »)."""
    return """<footer class="pied"><div class="interieur">
<p class="pied-orn" aria-hidden="true"><span></span><i></i><i></i><i></i><span></span></p>
</div></footer>"""


def bootstrap_recherche_racine(fragments):
    """Chargeur progressif de la recherche (accueil) : l'index léger des
    titres est chargé à la première frappe — résultats immédiats — puis les
    fragments de texte complet (par cycle) arrivent en arrière-plan et
    enrichissent les résultats sans nouvelle action de l'utilisateur."""
    liste = json.dumps(fragments, ensure_ascii=False)
    return """<script src="recherche.js"></script>
<script>
(function(){
var frags=""" + liste + r""";
var restants=frags.length;
var input=document.getElementById('champ');
function majStatut(txt){
var s=document.getElementById('statut');
if(!s)return;
s.hidden=!txt;s.textContent=txt||'';
}
window.__minhajRechercheUI=MinhajRecherche.installerUI({
input:input,
conteneur:document.getElementById('resultats'),
statut:document.getElementById('statut'),
chargerIndex:function(suivant,echec){
var t=document.createElement('script');
t.src='recherche/index-titres.js';
t.onload=function(){
if(!window.MINHAJ_INDEX){if(echec)echec('Index illisible.');return;}
MinhajRecherche.definirDonnees(window.MINHAJ_INDEX);window.MINHAJ_INDEX=null;suivant();
/* texte complet en arrière-plan : chaque fragment enrichit les résultats */
frags.forEach(function(src){
var s=document.createElement('script');
s.src=src;
s.onload=function(){
var pile=window.MINHAJ_TEXTE;window.MINHAJ_TEXTE=null;
if(pile)MinhajRecherche.ajouterTexte(pile);
restants--;
if(restants&&input.value.trim().length>=2)
majStatut('Résultats des titres affichés — texte complet en cours ('+(frags.length-restants)+'/'+frags.length+')…');
else majStatut('');
var ui=window.__minhajRechercheUI;ui&&ui.lancer();
};
s.onerror=function(){restants--;majStatut('');};
document.head.appendChild(s);
});
};
t.onerror=function(){if(echec)echec();};
document.head.appendChild(t);
}
});
/* ?q= — ouverture directe d'une recherche (SearchAction du JSON-LD) */
try{
var q=new URLSearchParams(location.search).get('q');
if(q&&q.trim().length>=2){input.value=q.trim();var ui=window.__minhajRechercheUI;if(ui)ui.lancer();}
}catch(e){}
})();
</script>"""


def coquille(titre, description, rel, programme_ar, date_fr, corps, scripts_html='',
             og_html='', jsonld_html=''):
    extras = ''
    if og_html:
        extras += '\n' + og_html
    if jsonld_html:
        extras += '\n' + jsonld_html
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{uniformiser_lettres(titre)}</title>
<meta name="description" content="{uniformiser_lettres(description)}">{extras}
<meta name="theme-color" content="#f5edda">
<meta name="generator" content="minhaj-build {date_fr}">
<link rel="icon" href="{FAVICON}">
<link rel="manifest" href="{rel}manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=Noto+Naskh+Arabic:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/style.css">
</head>
<body>
{entete(rel, programme_ar)}
{corps}
{pied(rel, date_fr)}
{script_sw(rel)}
{scripts_html}
</body>
</html>
"""


def carte_livre(b, href):
    n_total = len(b['lecons'])
    n_ok = sum(1 for l in b['lecons'] if l['ok'])
    pct = round(100 * n_ok / n_total) if n_total else 0
    classe = 'fait' if n_ok else 'a-faire'
    return f"""<span class="carte-cadre" data-sujet="{esc(b.get('sujetId') or '')}"><a class="carte {classe}" href="{href}">
<span class="puces"><span class="chip chip-sujet">{esc(b['sujetFr'])}</span></span>
<span class="t-ar" dir="rtl" lang="ar">{esc(b['titleAr'])}</span>
<span class="t-fr">{enrober_fdqa(esc(b['titleFr']))}</span>
<span class="carte-pied"><span class="compte">{n_ok} / {n_total} leçons transcrites</span>
<span class="mini-barre" aria-hidden="true"><span style="width:{pct}%"></span></span></span>
</a></span>"""


def grille_cartes(livres, hrefs):
    return '<section class="grille">\n' + '\n'.join(
        carte_livre(b, h) for b, h in zip(livres, hrefs)) + '\n</section>'


def html_cartes(livres, rel):
    hrefs = [f'{rel}livres/{b["slug"]}/' for b in livres]
    return grille_cartes(livres, hrefs)


def html_recherche():
    return """<section class="recherche" id="recherche">
<label class="hors-ecran" for="champ">Rechercher dans les leçons transcrites</label>
<input id="champ" type="search" autocomplete="off"
       placeholder="Rechercher dans les leçons transcrites — français ou arabe…">
<p id="statut" class="statut" hidden></p>
<div id="resultats" class="resultats" aria-live="polite"></div>
</section>"""


def nav_cycle_html(sections):
    """Barre d'onglets collante : un onglet par cycle (avec effectif) +
    bouton « tout déplier / replier ». Clic = ouvre la série demandée et
    referme les autres (comportement accordéon, géré par BOOTSTRAP_ACCUEIL)."""
    liens = []
    for sec in sections:
        liens.append(
            f'<a href="#cycle-{esc(sec["id"])}" data-cible="cycle-{esc(sec["id"])}" '
            f'style="--nav-coul:{sec["couleur"]};--nav-coul-f:{sec["nuit"]}">'
            f'<i aria-hidden="true"></i>{esc(sec["court"])}'
            f'<b class="nav-n">{sec["total"]}</b></a>')
    return ('<nav class="cycle-nav" aria-label="Niveaux scolaires"><div class="interieur">'
            '<span class="nav-titre">Choisir une série :</span>'
            + ''.join(liens) +
            '<button type="button" id="bascule-tout" class="nav-tout" '
            'aria-pressed="false">Tout déplier</button>'
            '</div></nav>')


BOOTSTRAP_ACCUEIL = r"""<script>
(function(){
'use strict';
var nav=document.querySelector('.cycle-nav');
var cycles=[].slice.call(document.querySelectorAll('details.cycle'));
var niveaux=[].slice.call(document.querySelectorAll('details.niveau'));
var repliables=cycles.concat(niveaux);
var bouton=document.getElementById('bascule-tout');
var memo=false;
try{memo=!!window.sessionStorage;}catch(e){memo=false;}
function maj(){
  cycles.forEach(function(c){
    var t=nav?nav.querySelector('a[data-cible="'+c.id+'"]'):null;
    if(t){if(c.open){t.setAttribute('data-ouvert','');}else{t.removeAttribute('data-ouvert');}}
  });
  if(bouton){
    var tous=repliables.length>0&&repliables.every(function(d){return d.open;});
    bouton.textContent=tous?'Tout replier':'Tout déplier';
    bouton.setAttribute('aria-pressed',tous?'true':'false');
  }
  if(memo){try{
    sessionStorage.setItem('minhaj-cycles',
      cycles.filter(function(c){return c.open;}).map(function(c){return c.id;}).join(','));
    sessionStorage.setItem('minhaj-niveaux',
      niveaux.filter(function(n){return n.open;}).map(function(n){return n.id;}).join(','));
  }catch(e){}}
}
function ouvrirSeul(cible){
  cycles.forEach(function(c){c.open=(c===cible);});
  maj();
}
repliables.forEach(function(d){d.addEventListener('toggle',maj);});
if(nav){
  nav.addEventListener('click',function(ev){
    var a=ev.target&&ev.target.closest?ev.target.closest('a[data-cible]'):null;
    if(!a)return;
    var cible=document.getElementById(a.getAttribute('data-cible'));
    if(!cible)return;
    ev.preventDefault();
    var ouverts=cycles.filter(function(c){return c.open;});
    if(cible.open&&ouverts.length===1){cible.scrollIntoView({behavior:'smooth',block:'start'});return;}
    ouvrirSeul(cible);
    if(history.replaceState)history.replaceState(null,'','#'+cible.id);
    cible.scrollIntoView({behavior:'smooth',block:'start'});
  });
}
if(bouton){
  bouton.addEventListener('click',function(){
    var tous=repliables.length>0&&repliables.every(function(d){return d.open;});
    repliables.forEach(function(d){d.open=!tous;});
    maj();
    if(nav){
      if(tous){nav.scrollIntoView({behavior:'smooth',block:'start'});}
      else{window.scrollTo({top:0,behavior:'smooth'});}
    }
  });
}
function ouvrirAncetres(el){
  var d=el;
  while(d){
    if(d.tagName==='DETAILS'&&!d.open)d.open=true;
    d=d.parentElement&&d.parentElement.closest?d.parentElement.closest('details'):null;
  }
}
function traiterAncre(){
  var id;
  try{id=decodeURIComponent((location.hash||'').slice(1));}catch(e){id=(location.hash||'').slice(1);}
  if(!id)return;
  var el=document.getElementById(id);
  if(!el)return;
  ouvrirAncetres(el);
  maj();
  setTimeout(function(){el.scrollIntoView({behavior:'smooth',block:'start'});},80);
}
window.addEventListener('hashchange',traiterAncre);
window.addEventListener('beforeprint',function(){repliables.forEach(function(d){d.open=true;});maj();});
if(memo&&!location.hash){
  try{
    ['minhaj-cycles','minhaj-niveaux'].forEach(function(cle){
      var memoStr=sessionStorage.getItem(cle)||'';
      if(memoStr){memoStr.split(',').forEach(function(id){
        var d=document.getElementById(id);if(d)d.open=true;});}
    });
  }catch(e){}
}
maj();
traiterAncre();
})();
</script>"""


def page_accueil(livres, programme, date_fr, fragments_recherche):
    n_total = sum(len(b['lecons']) for b in livres)
    n_ok = sum(1 for b in livres for l in b['lecons'] if l['ok'])
    pct = round(100 * n_ok / n_total) if n_total else 0
    # documents traduits (leçons + introductions) et cap savant franchi ;
    # la barre publique se lit sur le corpus ENTIER (leçons + introductions,
    # transcrites ou non) pour ne pas présenter le sous-ensemble déjà fait
    # comme terminé (R721 — clarif demande utilisateur W72bis)
    n_docs = n_ok + sum(1 for b in livres if b['intro'] and b['intro']['htmlFr'])
    n_corpus_docs = n_total + sum(1 for b in livres if b['intro'])
    n_sav_docs = (sum(1 for b in livres for l in b['lecons'] if l['ok'] and l['savante'])
                  + sum(1 for b in livres if b['intro'] and b['intro']['htmlFr'] and b['intro']['savante']))
    n_attente = n_docs - n_sav_docs
    n_comm = (sum(1 for b in livres for l in b['lecons'] if l.get('comm'))
              + sum(1 for b in livres if b['intro'] and b['intro'].get('comm')))
    nom_ar = programme.get('nameAr', 'المنهج النموذجي للتعليم العتيق')
    nom_fr = programme.get('nameFr') or 'Programme modèle de l’enseignement traditionnel'
    editeur_fr = programme.get('publisherFr') or 'Ministère des Habous et des Affaires islamiques — Royaume du Maroc'

    # ---- bibliothèque rangée par cycle scolaire puis par année
    #      chaque cycle est un onglet rétractable (details/summary) et chaque
    #      niveau un sous-onglet imbriqué (details.niveau) : trois clics
    #      maximum pour atteindre les cartes, l'accueil reste compact.
    sections = groupes_niveaux(livres)
    sections_html = []
    for i, sec in enumerate(sections, start=1):
        niveaux_html = []
        for j, (nid, nfr, nar, badge, bs) in enumerate(sec['niveaux']):
            niveaux_html.append(html_niveau_accordeon(
                nid, nfr, nar, badge, bs, ''))
        sections_html.append(
            f'<details class="cycle" id="cycle-{esc(sec["id"])}" data-cycle="{esc(sec["id"])}" style="{style_cycle(sec)}">\n'
            + html_cycle_bande(sec, indice=i) + '\n'
            + '<div class="cycle-corps">\n' + '\n'.join(niveaux_html) + '\n</div>\n</details>')


    corps = f"""<section class="heros pleine" id="accueil">
<div class="heros-interieur">
<p class="surline">{esc(nom_fr)} — {esc(editeur_fr)}</p>
<h1><span class="arabe" dir="rtl" lang="ar">{esc(nom_ar)}</span></h1>
<p class="sous">Collection de {len(livres)} manuels scolaires marocains d’enseignement traditionnel, transcrits mot à mot en arabe et accompagnés d’une traduction savante en français, leçon par leçon — rangés ici du primaire au lycée.</p>
<div class="ornement" aria-hidden="true"><span></span><i></i><i></i><i></i><span></span></div>
<div class="stats">
<div class="stat"><b>{len(livres)}</b><span>manuels</span></div>
<div class="stat"><b>{n_ok}</b><span>leçons transcrites</span></div>
<div class="stat"><b>{n_sav_docs}</b><span>documents savants</span></div>
<div class="stat"><b>{pct} %</b><span>du corpus</span></div>
</div>
<div class="prog"><div class="barre"><span style="width:{pct}%"></span></div>
<p class="compte"><strong>{n_ok} / {n_total}</strong> leçons transcrites · mise à jour : {date_fr}</p></div>
<div class="prog prog-savante"><div class="barre barre-savante"><span style="width:{round(100 * n_sav_docs / n_corpus_docs) if n_corpus_docs else 0}%"></span></div>
<p class="compte"><strong>{n_sav_docs} / {n_corpus_docs}</strong> documents en traduction savante (leçons + introductions) · {n_attente} en attente du cap · {n_total - n_ok} leçons encore à transcrire</p></div>
{html_recherche()}
</div>
</section>
{nav_cycle_html(sections)}
<main>
{''.join(sections_html)}
</main>
"""
    meta_desc = (f'Sommaire des {len(livres)} manuels du المنهج النموذجي للتعليم العتيق, '
                 'rangés par niveau scolaire (primaire, collège, lycée) : leçons transcrites '
                 'mot à mot en arabe, traduction savante en français leçon par leçon. '
                 'Recherche globale en français et en arabe.')
    jsonld = _ld([
        {'@context': 'https://schema.org', '@type': 'WebSite',
         'name': 'Minhaj — المنهاج النموذجي للتعليم العتيق',
         'alternateName': 'Minhaj', 'url': BASE_URL,
         'inLanguage': ['fr', 'ar'], 'description': meta_desc,
         'potentialAction': {'@type': 'SearchAction',
                             'target': {'@type': 'EntryPoint',
                                        'urlTemplate': BASE_URL + 'index.html?q={search_term_string}'},
                             'query-input': 'required name=search_term_string'}},
        {'@context': 'https://schema.org', '@type': 'CollectionPage',
         'name': 'Minhaj — manuels de l’enseignement traditionnel (Maroc)',
         'url': BASE_URL, 'inLanguage': ['fr', 'ar'],
         'isPartOf': {'@type': 'WebSite', 'url': BASE_URL},
         'description': meta_desc},
    ])
    og = _og('Minhaj — manuels de l’enseignement traditionnel (Maroc)', meta_desc, BASE_URL)
    return coquille(
        'Minhaj — manuels de l’enseignement traditionnel (Maroc)',
        meta_desc,
        '', nom_ar, date_fr, corps,
        bootstrap_recherche_racine(fragments_recherche) + '\n' + BOOTSTRAP_ACCUEIL,
        og_html=og, jsonld_html=jsonld), n_ok, n_total




def html_liste_lecons(livre):
    items = []
    if livre['intro']:
        it = livre['intro']
        ar = f'<span class="t-ar" dir="rtl" lang="ar">{esc(it["titreAr"])}</span>' if it['titreAr'] else ''
        lib = f'<span class="libelles">{ar}<span class="t-fr">{enrober_fdqa(esc(it["titreFr"]))}</span></span>'
        puce_intro = (f'<span class="puce-trad sav" title="Traduction savante — rédigée à la main '
                      f'ou traduite puis relue et validée">✦ savante</span>'
                      if it.get('savante') and it.get('htmlFr') else '')
        puce_comm_i = (f'<span class="puce-comm" title="Commentaire pédagogique disponible">'
                       f'✧ comm.</span>') if it.get('comm') else ''
        items.append(f'<li class="intro-l fait"><a href="introduction.html"><span class="badge" aria-hidden="true">✦</span>{lib}{puce_intro}{puce_comm_i}</a></li>')
    for l in livre['lecons']:
        badge = f'<span class="badge" aria-hidden="true">{l["num"]}</span>'
        ar = f'<span class="t-ar" dir="rtl" lang="ar">{esc(l["titleAr"])}</span>' if l['titleAr'] else ''
        fr = f'<span class="t-fr">{enrober_fdqa(esc(l["titleFr"]))}</span>' if l['titleFr'] else ''
        lib = f'<span class="libelles">{ar}{fr}</span>'
        pdf = f'<a class="pdf" href="{esc(l["pdfUrl"])}" target="_blank" rel="noopener">PDF officiel</a>' if l['pdfUrl'] else ''
        if l['ok']:
            puce = (f'<span class="puce-trad sav" title="Traduction savante — rédigée à la main '
                    f'ou traduite puis relue et validée">✦ savante</span>' if l['savante']
                    else '<span class="puce-trad auto" title="Traduction automatique — en attente '
                         'du cap de la traduction savante">auto</span>')
            puce_comm = (f'<span class="puce-comm" title="Commentaire pédagogique disponible">'
                         f'✧ comm.</span>') if l.get('comm') else ''
            items.append(f'<li class="fait"><a href="{url_lecon(l["docId"])}.html">{badge}{lib}{puce}{puce_comm}</a></li>')
        else:
            items.append(f'<li class="a-faire"><span class="ligne-lecon">{badge}{lib}{pdf}</span></li>')
    return '<ol class="lecons">\n' + '\n'.join(items) + '\n</ol>'


def activite_git(maxi=8):
    """Dernières livraisons du dépôt (rendus automatiques [ci] exclus) —
    alimente la section « Dernières livraisons des trois IA » de la page
    avancement. Lecture git locale, sans réseau ; en cas d’indisponibilité
    (git absent, clone superficiel trop court), renvoie une liste vide et la
    section est simplement omise. Demande utilisateur R721 (c) : voir à
    chaque poussée ce que chaque IA a livré."""
    try:
        fmt = '%cd\x1f%s'
        p = subprocess.run(
            ['git', 'log', '-16', '--no-merges',
             '--date=format:%d/%m/%Y à %H:%M UTC', '--format=' + fmt],
            capture_output=True, text=True, timeout=15, check=False)
        if p.returncode != 0:
            return []
        lignes = []
        for brut in p.stdout.splitlines():
            if '\x1f' not in brut:
                continue
            d, sujet = brut.split('\x1f', 1)
            if sujet.startswith('[ci]'):
                continue  # rendu automatique — pas une livraison humaine/IA
            zone = 'IA-1'
            if sujet.startswith('IA-2') or sujet.startswith('Z2-'):
                zone = 'IA-2'
            elif sujet.startswith('IA-3') or sujet.startswith('W2'):
                zone = 'IA-3'
            if len(sujet) > 150:
                sujet = sujet[:150].rstrip() + '…'
            lignes.append((d, zone, sujet))
            if len(lignes) >= maxi:
                break
        return lignes
    except Exception:
        return []


def page_avancement(livres, programme, date_fr):
    """Page « Avancement » — documents faits / restants, par cycle et par
    manuel. Régénérée à chaque construction ; la CI reconstruit et publie le
    rendu à chaque poussée (quelle que soit l’IA), les compteurs restent
    donc synchrones avec les données du dépôt."""
    nom_ar = programme.get('nameAr', 'المنهاج النموذجي للتعليم العتيق')
    n_total = sum(len(b['lecons']) for b in livres)
    n_ok = sum(1 for b in livres for l in b['lecons'] if l['ok'])
    n_reste = n_total - n_ok
    n_intros = sum(1 for b in livres if b['intro'] and b['intro']['htmlFr'])
    n_docs = n_ok + n_intros
    # corpus entier (leçons + introductions) : dénominateur honnête pour la
    # barre savante — les leçons non transcrites comptent dans le reste
    n_corpus_docs = n_total + sum(1 for b in livres if b['intro'])
    n_sav = (sum(1 for b in livres for l in b['lecons'] if l['ok'] and l['savante'])
             + sum(1 for b in livres if b['intro'] and b['intro']['htmlFr']
                   and b['intro']['savante']))
    n_attente = n_docs - n_sav
    n_comm = (sum(1 for b in livres for l in b['lecons'] if l.get('comm'))
              + sum(1 for b in livres if b['intro'] and b['intro'].get('comm')))
    lib_cycle = {c[0]: c[1] for c in CYCLES}
    coul_cycle = {c[0]: c[4] for c in CYCLES}

    # ---- activité des trois IA (dernières livraisons, lecture git locale)
    # Zones du partage « traduction seule » (carte : scripts-translate/
    # PARTAGE-TRADUCTION.md) : IA-2 = préparatoire (*-ep), IA-3 = secondaire
    # (*-es + usul-fiqh/tafsir/fikr tanawi), IA-1 = lycée (taqtit,
    # fikr-islami, qiraat, ulum-hadith, hadith-tanawi-3) + orchestration.
    tot_ep = sum(len(b['lecons']) for b in livres if b['cycle'] == 'ep')
    ok_ep = sum(1 for b in livres if b['cycle'] == 'ep'
                for l in b['lecons'] if l['ok'])
    tot_sup = sum(len(b['lecons']) for b in livres
                  if b['cycle'] in ('es', 'tanawi'))
    ok_sup = sum(1 for b in livres if b['cycle'] in ('es', 'tanawi')
                 for l in b['lecons'] if l['ok'])
    activite = activite_git()
    lignes_act = []
    coul_ia = {'IA-1': '#614f38', 'IA-2': '#4f611d', 'IA-3': '#9c4a12'}

    # ---- carte de partage : compteurs par zone recalculés en direct depuis
    # les livres (volumes attribués posés au 21 novembre 2026, R777)
    def _reste_zone(slugs):
        return sum(1 for b in livres if b['slug'] in slugs
                   for l in b['lecons'] if not l['ok'])

    total_partage = sum(z[4] for z in ZONES_PARTAGE)
    zones_stats = [(z[0], z[1], z[2], z[4], _reste_zone(set(z[3])))
                   for z in ZONES_PARTAGE]
    restes_zones = [zs[4] for zs in zones_stats]
    reste_zones = sum(restes_zones)
    fait_partage = max(0, total_partage - reste_zones)
    pct_partage = (round(100 * fait_partage / total_partage)
                   if total_partage else 0)
    hors_partage_reste = n_reste - reste_zones
    if hors_partage_reste > 0:
        note_hors_partage = (
            f'Hors partage&nbsp;: {hors_partage_reste} leçons restantes dans '
            'des manuels non attribués')
    else:
        note_hors_partage = 'Manuels hors partage&nbsp;: tous à jour'
    bloc_zones = ''
    for i, (zid, zrole, zlivres, zattrib, rz) in enumerate(zones_stats):
        fin = '&nbsp;; ' if i < len(zones_stats) - 1 else '. '
        bloc_zones += (
            f'<b>{zid}</b> — {zrole}&nbsp;: {zlivres} — '
            f'<strong>{rz} restantes</strong> sur {zattrib} attribuées '
            f'({max(0, zattrib - rz)} faites){fin}')
    for d, zone, sujet in activite:
        lignes_act.append(
            f'<tr><td class="n av-date">{esc(d)}</td>'
            f'<td><span class="chip chip-sujet" style="color:{coul_ia.get(zone, "#614f38")}">{zone}</span></td>'
            f'<td class="av-livr">{esc(uniformiser_lettres(sujet))}</td></tr>')
    if activite:
        corps_act = f"""<section class="av-bloc" id="activite">
<h2>Dernières livraisons des trois IA</h2>
<p class="av-note">Chaque poussée sur le dépôt déclenche automatiquement la reconstruction et la
republication du site (CI «&nbsp;Rendu du site&nbsp;») — tous les compteurs de cette page restent donc
synchrones des données. Trois agents travaillent en parallèle sur des zones distinctes (carte de
partage&nbsp;: scripts-translate/PARTAGE-TRADUCTION.md, établie le 21 novembre 2026 pour {total_partage}
leçons&nbsp;; compteur du moment recalculé en direct&nbsp;: <strong>{n_reste} leçons restantes</strong>)&nbsp;:
{bloc_zones}{note_hors_partage}. Dernières livraisons&nbsp;:</p>
<div class="av-table-wrap"><table class="av-table av-act">
<thead><tr><th>Date</th><th>Agent</th><th>Livraison</th></tr></thead>
<tbody>{chr(10).join(lignes_act)}</tbody>
</table></div>
</section>"""
    else:
        corps_act = ''

    # ---- synthèse par cycle (ordre de lecture)
    lignes_cycle = []
    for cid, clib, ccomplet, car, coul, _prof, _voile in CYCLES:
        bs = [b for b in livres if (b['cycle'] or 'autre') == cid]
        if not bs:
            continue
        tot = sum(len(b['lecons']) for b in bs)
        ok = sum(1 for b in bs for l in b['lecons'] if l['ok'])
        pct = round(100 * ok / tot) if tot else 0
        lignes_cycle.append(
            f'<tr><td><span class="chip chip-sujet" style="color:{coul}">{esc(clib)}</span></td>'
            f'<td class="arabe" dir="rtl" lang="ar">{esc(car)}</td>'
            f'<td class="n">{len(bs)} manuels</td><td class="n">{tot}</td>'
            f'<td class="n">{ok}</td><td class="n reste">{tot - ok}</td>'
            f'<td><span class="av-barre" aria-hidden="true"><span style="width:{pct}%;'
            f'background:{coul}"></span></span> <span class="pct">{pct} %</span></td></tr>')

    # ---- tableau par manuel : cycle, manuel, faits, restants
    ordre_cycle = {c[0]: i for i, c in enumerate(CYCLES)}
    lignes = []
    for b in sorted(livres, key=lambda x: (ordre_cycle.get(x['cycle'], 9),
                                           -sum(1 for l in x['lecons'] if not l['ok']),
                                           x['slug'])):
        tot = len(b['lecons'])
        ok = sum(1 for l in b['lecons'] if l['ok'])
        sav = sum(1 for l in b['lecons'] if l['ok'] and l['savante'])
        com = sum(1 for l in b['lecons'] if l.get('comm'))
        pct = round(100 * ok / tot) if tot else 0
        reste = tot - ok
        coul = coul_cycle.get(b['cycle'] or '', '#614f38')
        lignes.append(
            f'<tr><td><span class="chip chip-sujet" style="color:{coul}">'
            f'{esc(lib_cycle.get(b["cycle"], b["cycle"] or "—"))}</span></td>'
            f'<td class="av-livre"><a href="livres/{b["slug"]}/">'
            f'<span class="t-ar" dir="rtl" lang="ar">{esc(b["titleAr"])}</span>'
            f'<span class="t-fr">{enrober_fdqa(esc(b["titleFr"]))}</span></a></td>'
            f'<td class="n">{tot}</td><td class="n">{ok}</td>'
            f'<td class="n{" av-zero" if reste == tot and tot else " reste"}">{reste}</td>'
            f'<td class="n">{sav}</td><td class="n">{com}</td>'
            f'<td><span class="av-barre" aria-hidden="true"><span style="width:{pct}%;'
            f'background:{coul}"></span></span> <span class="pct">{pct} %</span></td></tr>')

    corps = f"""<section class="heros pleine" id="avancement">
<div class="heros-interieur">
<p class="surline">Suivi du projet — mise à jour : {date_fr}</p>
<h1><span class="arabe" dir="rtl" lang="ar">مؤشرات المشروع</span> Avancement du corpus</h1>
<p class="sous">Documents faits et documents restants — leçons transcrites, cap de la traduction
savante et commentaires pédagogiques, au global, par cycle et par manuel. Cette page est
régénérée à chaque construction du site&nbsp;; chaque poussée sur le dépôt (qu’elle vienne de
l’IA-1, de l’IA-2 ou de l’IA-3) déclenche une reconstruction automatique et une republication.</p>
<div class="stats">
<div class="stat"><b>{n_total}</b><span>leçons au corpus</span></div>
<div class="stat"><b>{n_ok}</b><span>transcrites</span></div>
<div class="stat"><b>{n_reste}</b><span>à transcrire</span></div>
<div class="stat"><b>{n_sav}</b><span>documents savants</span></div>
<div class="stat"><b>{n_comm}</b><span>commentaires écrits</span></div>
</div>
<div class="prog"><div class="barre"><span style="width:{round(100 * n_ok / n_total) if n_total else 0}%"></span></div>
<p class="compte"><strong>{n_ok} / {n_total}</strong> leçons transcrites — <strong>{n_reste}</strong> restantes</p></div>
<div class="prog prog-savante"><div class="barre barre-savante"><span style="width:{round(100 * n_sav / n_corpus_docs) if n_corpus_docs else 0}%"></span></div>
<p class="compte"><strong>{n_sav} / {n_corpus_docs}</strong> documents en traduction savante (leçons + introductions) · {n_attente} en attente du cap · {n_reste} leçons encore à transcrire</p></div>
<div class="prog prog-partage"><div class="barre"><span style="width:{pct_partage}%;background:#614f38"></span></div>
<p class="compte"><strong>{fait_partage} / {total_partage}</strong> leçons faites depuis le partage des trois IA (21 novembre 2026) — restantes&nbsp;: IA-1 {restes_zones[0]} · IA-2 {restes_zones[1]} · IA-3 {restes_zones[2]}</p></div>
<p class="compte lien-av-line"><a class="lien-av" href="avancement.html">→ Avancement détaillé&nbsp;: documents faits et restants, cycle par cycle et manuel par manuel</a></p>
</div>
</section>
<main>
{corps_act}
<section class="av-bloc">
<h2>Synthèse par cycle</h2>
<div class="av-table-wrap"><table class="av-table">
<thead><tr><th>Cycle</th><th>السلك</th><th>Manuels</th><th>Leçons</th><th>Transcrites</th><th>Restantes</th><th>Progression</th></tr></thead>
<tbody>{''.join(lignes_cycle)}</tbody>
</table></div>
</section>
<section class="av-bloc">
<h2>Détail par manuel</h2>
<p class="av-note">Classement&nbsp;: cycles dans l’ordre de lecture, puis manuels ayant le plus de leçons à transcrire. «&nbsp;Savantes&nbsp;» compte les leçons ayant franchi le cap de la traduction savante (les {n_intros} introductions, toutes savantes, s’ajoutent au total global). «&nbsp;Commentaires&nbsp;» compte les commentaires pédagogiques écrits (✧).</p>
<div class="av-table-wrap"><table class="av-table">
<thead><tr><th>Cycle</th><th>Manuel</th><th>Leçons</th><th>Transcrites</th><th>Restantes</th><th>Savantes</th><th>Comm.</th><th>Progression</th></tr></thead>
<tbody>{chr(10).join(lignes)}</tbody>
</table></div>
</section>
</main>"""
    meta_desc = (f'Avancement du corpus Minhāj : {n_ok} / {n_total} leçons transcrites, '
                 f'{n_reste} à transcrire, {n_sav} documents savants, {n_comm} commentaires '
                 'pédagogiques — détail par cycle et par manuel.')
    jsonld = _ld([{'@context': 'https://schema.org', '@type': 'WebPage',
                   'name': 'Avancement du corpus', 'url': BASE_URL + 'avancement.html',
                   'inLanguage': 'fr', 'isPartOf': {'@type': 'WebSite', 'url': BASE_URL},
                   'description': meta_desc}])
    og = _og('Avancement du corpus — Minhāj', meta_desc, BASE_URL + 'avancement.html')
    return coquille('Avancement du corpus | Minhaj', esc(meta_desc), '', nom_ar, date_fr,
                    corps, og_html=og, jsonld_html=jsonld)


def page_sommaire_livre(livre, programme_ar, date_fr):
    n_total = len(livre['lecons'])
    n_ok = sum(1 for l in livre['lecons'] if l['ok'])
    pct = round(100 * n_ok / n_total) if n_total else 0
    n_sav = sum(1 for l in livre['lecons'] if l['ok'] and l['savante'])
    n_att = n_ok - n_sav
    n_comm_livre = (sum(1 for l in livre['lecons'] if l.get('comm'))
                    + (1 if livre['intro'] and livre['intro'].get('comm') else 0))
    ligne_comm = (f'<p class="compte comm-compte-livre">✧ {n_comm_livre} commentaire'
                  f'{"s" if n_comm_livre > 1 else ""} pédagogique'
                  f'{"s" if n_comm_livre > 1 else ""} rédigé'
                  f'{"s" if n_comm_livre > 1 else ""} dans ce manuel</p>'
                  if n_comm_livre else '')
    pdf_chip = (f'<a class="chip chip-lien" href="{esc(livre["pdfUrl"])}" target="_blank" rel="noopener">PDF du manuel</a>'
                if livre['pdfUrl'] else '')
    fil = (f'<nav class="fil"><a href="../../index.html">Accueil</a><span class="sep">›</span>'
           f'<a href="../../index.html#cycle-{esc(livre["cycle"])}">{esc({c[1]: c[1] for c in CYCLES}.get(livre["cycle"], "Bibliothèque"))}</a><span class="sep">›</span>'
           f'<a href="../../index.html#niveau-{esc(livre["niveauId"])}">{esc(livre["niveauFr"])}</a><span class="sep">›</span>'
           f'<span>{enrober_fdqa(esc(livre["titleFr"]))}</span></nav>') if livre['cycle'] in {c[0] for c in CYCLES} else (
           f'<nav class="fil"><a href="../../index.html">Accueil</a><span class="sep">›</span>'
           f'<span>{enrober_fdqa(esc(livre["titleFr"]))}</span></nav>')
    corps = f"""<main>
{fil}
<header class="livre-tete" data-sujet="{esc(livre['sujetId'] or '')}">
<p class="puces"><span class="chip chip-sujet">{esc(livre['sujetFr'])}</span><span class="chip">{esc(livre['niveauFr'])}</span>{pdf_chip}</p>
<h1><span class="arabe" dir="rtl" lang="ar">{esc(livre['titleAr'])}</span></h1>
<p class="t-fr">{enrober_fdqa(esc(livre['titleFr']))}</p>
<div class="ornement" aria-hidden="true"><span></span><i></i><i></i><i></i><span></span></div>
<div class="prog"><div class="barre"><span style="width:{pct}%"></span></div>
<p class="compte"><strong>{n_ok} / {n_total}</strong> leçons transcrites</p></div>
<div class="prog prog-savante"><div class="barre barre-savante"><span style="width:{round(100 * n_sav / n_ok) if n_ok else 0}%"></span></div>
<p class="compte"><strong>{n_sav} / {n_ok}</strong> leçons en traduction savante · {n_att} en attente du cap savant</p></div>
{ligne_comm}
</header>
{html_liste_lecons(livre)}
</main>"""
    description = (f"{livre['titleFr']} ({livre['sujetFr']}, {livre['niveauFr']}) : "
                   f"{n_ok} leçons transcrites sur {n_total}, transcription mot à mot en arabe "
                   f"et traduction savante en français.")
    dans_cycles = livre['cycle'] in {c[0] for c in CYCLES}
    segments = [('Accueil', BASE_URL)]
    if dans_cycles:
        cycle_fr = {c[0]: c[1] for c in CYCLES}.get(livre['cycle'], 'Bibliothèque')
        segments.append((cycle_fr, BASE_URL + 'index.html#cycle-' + livre['cycle']))
        segments.append((livre['niveauFr'] or 'Niveau', BASE_URL + 'index.html#niveau-' + (livre['niveauId'] or '')))
    segments.append((livre['titleFr'], BASE_URL + f"livres/{livre['slug']}/"))
    jsonld = _ld([
        {'@context': 'https://schema.org', '@type': 'Book',
         'name': livre['titleFr'], 'alternateName': livre['titleAr'],
         'url': BASE_URL + f"livres/{livre['slug']}/",
         'inLanguage': 'ar', 'description': description,
         'publisher': {'@type': 'Organization',
                       'name': 'Ministère des Habous et des Affaires islamiques — Royaume du Maroc'},
         'isPartOf': {'@type': 'WebSite', 'name': 'Minhaj', 'url': BASE_URL}},
        _fil_jsonld(segments),
    ])
    og = _og(f"{livre['titleFr']} — sommaire | Minhaj", description,
             BASE_URL + f"livres/{livre['slug']}/")
    return coquille(
        f"{livre['titleFr']} — sommaire | Minhaj",
        esc(description), '../../', programme_ar, date_fr, corps,
        og_html=og, jsonld_html=jsonld)


def html_pn(prec, suiv, url_sommaire):
    def bloc(el, cote):
        if el:
            rel_attr = ' rel="prev"' if cote == 'prec' else ' rel="next"'
            fleche = '←' if cote == 'prec' else '→'
            return (f'<a class="pn-{cote}" href="{el["url"]}"{rel_attr}>'
                    f'<span class="pn-l">{"Précédent" if cote == "prec" else "Suivant"}</span>'
                    f'<span class="pn-t">{fleche} {enrober_fdqa(esc(el["label"]))}</span></a>')
        texte = 'Début du livre' if cote == 'prec' else 'Fin des pages transcrites'
        return f'<span class="pn-vide"><span class="pn-l">{"Précédent" if cote == "prec" else "Suivant"}</span><span class="pn-t">{texte}</span></span>'

    return (f'<nav class="pn" aria-label="Navigation entre les leçons">{bloc(prec, "prec")}'
            f'<a class="pn-sommaire" href="{url_sommaire}">Sommaire du livre</a>'
            f'{bloc(suiv, "suiv")}</nav>')


def page_lecon(livre, lecon, prec, suiv, programme_ar, date_fr):
    titre_page = f"Leçon {lecon['num']} — {livre['titleFr']} | Minhaj"
    description = description_lecon(lecon['htmlFr'])
    fil_niveau = (f'<a href="../../index.html#niveau-{esc(livre["niveauId"])}">{esc(livre["niveauFr"])}</a><span class="sep">›</span>'
                  if livre['niveauId'] else '')
    fil = (f'<nav class="fil"><a href="../../index.html">Accueil</a><span class="sep">›</span>'
           f'{fil_niveau}'
           f'<a href="index.html">{enrober_fdqa(esc(livre["titleFr"]))}</a><span class="sep">›</span>'
           f'<span>Leçon {lecon["num"]}</span></nav>')
    puce_trad = ('<span class="puce-trad sav" title="Traduction savante — rédigée à la main '
                 'ou traduite puis relue et validée">✦ Traduction savante</span>' if lecon['savante']
                 else '<span class="puce-trad auto" title="Traduction automatique — en attente '
                      'du cap de la traduction savante">Traduction automatique — relecture savante en cours</span>')
    puce_ia = (f'<span class="puce-trad auto" title="Agent de traduction — auteur de la traduction '
               f'de cette leçon">Par {esc(lecon.get("ia", "IA-1"))}</span>')
    etat = f'<p class="trad-etat">{puce_trad} {puce_ia}</p>'
    # Mission « leçon + commentaire » : le commentaire s'ajoute SOUS la leçon
    # (mode les-deux, défaut), est masqué (mode lecon) ou remplace la leçon
    # quand il existe (mode commentaire — repli sur la leçon sinon).
    # Accessibilité (audit R713, suite P0) : toute page de leçon porte UN h1.
    # Si le contenu traduit n'en contient aucun, le titre de la leçon est
    # injecté en tête d'article — comme les introductions depuis R713.
    html_fr = enrober_fdqa(lecon['htmlFr'])
    if '<h1' not in html_fr.lower():
        titre_h1 = (lecon['titleFr'] or lecon['titleAr'] or f"Leçon {lecon['num']}").strip()
        html_fr = f'<h1>{esc(titre_h1)}</h1>\n{html_fr}'
    # Bandeau « L'essentiel » au-dessus du texte + notes ✦ ancrées au passage
    # cible — le marquage s'ajoute au rendu, sans toucher au htmlFr source.
    ancrees = False
    if MODE_COMM != 'lecon' and lecon.get('comm'):
        html_fr, bloc_comm, ancrees = contenu_avec_commentaire(html_fr, lecon['comm'])
    else:
        bloc_comm = ''
    html_ar = uniformiser_lettres((lecon.get('htmlAr') or '').strip())
    if html_ar:
        html_ar = miser_en_page(html_ar, arabe=True)   # Z2-105 — notes de production repliées
        if '<h1' not in html_ar.lower():
            html_ar = f'<h1>{esc(lecon["titleAr"])}</h1>\n{html_ar}'
        bascule = (
            '<div class="bascule-lang" role="tablist">'
            '<button type="button" class="actif" data-lang="fr" aria-pressed="true">Français</button>'
            '<button type="button" data-lang="ar" aria-pressed="false">العربية</button></div>\n'
            '<style>.bascule-lang{display:flex;gap:8px;margin:18px 0 0}'
            '.bascule-lang button{font:inherit;padding:7px 18px;border-radius:99px;'
            'border:1px solid var(--ligne-2,#d8cfb4);background:transparent;cursor:pointer}'
            '.bascule-lang button.actif{background:var(--olive-f,#5b6a2c);color:#f2ecd9;'
            'border-color:var(--olive-f,#5b6a2c)}'
            '.contenu-ar{direction:rtl;text-align:right;line-height:1.9;font-size:1.06rem}'
            '.contenu-ar ul{padding-right:1.6em;padding-left:0}'
            '.contenu-ar h1,.contenu-ar h2,.contenu-ar h3,.contenu-ar h4{text-align:right}</style>\n'
            '<script>(function(){var bs=document.querySelectorAll(".bascule-lang button");if(!bs.length)return;'
            'var fr=document.querySelector(".lang-fr"),ar=document.querySelector(".lang-ar");'
            'bs.forEach(function(b){b.addEventListener("click",function(){'
            'bs.forEach(function(x){x.classList.toggle("actif",x===b);'
            'x.setAttribute("aria-pressed",x===b?"true":"false")});'
            'var a=b.dataset.lang==="ar";fr.hidden=a;ar.hidden=!a;});});})();</script>'
        )
        html_fr = miser_en_page(html_fr)          # Z2-105 — structure éditoriale posée au rendu
        html_fr = poser_espaces_phrases(html_fr)
        html_fr = poser_lettrines(html_fr)
        article = (f'{bascule}\n<article class="contenu lang-fr'
                   f'{" avec-notes" if ancrees else ""}">\n{html_fr}\n</article>\n'
                   f'<article class="contenu contenu-ar lang-ar" dir="rtl" lang="ar" hidden>'
                   f'\n{html_ar}\n</article>')
    else:
        html_fr = miser_en_page(html_fr)          # Z2-105 — structure éditoriale posée au rendu
        html_fr = poser_espaces_phrases(html_fr)
        html_fr = poser_lettrines(html_fr)
        article = f'<article class="contenu{" avec-notes" if ancrees else ""}">\n{html_fr}\n</article>'
    if MODE_COMM == 'commentaire' and bloc_comm:
        corps_centre = bloc_comm
    elif bloc_comm:
        corps_centre = article + '\n' + bloc_comm
    else:
        corps_centre = article
    corps = f"""<main class="lecture{" avec-notes" if ancrees else ""}">
{fil}
{etat}
{corps_centre}
{html_pn(prec, suiv, 'index.html')}
</main>"""
    segments = [('Accueil', BASE_URL)]
    if livre['niveauId']:
        segments.append((livre['niveauFr'] or 'Niveau', BASE_URL + 'index.html#niveau-' + livre['niveauId']))
    segments.append((livre['titleFr'], BASE_URL + f"livres/{livre['slug']}/"))
    segments.append((f"Leçon {lecon['num']}", BASE_URL + f"livres/{livre['slug']}/{url_lecon(lecon['docId'])}.html"))
    jsonld = _ld([
        {'@context': 'https://schema.org', '@type': 'Article',
         'headline': f"Leçon {lecon['num']} — {livre['titleFr']}",
         'inLanguage': 'fr', 'description': description,
         'url': BASE_URL + f"livres/{livre['slug']}/{url_lecon(lecon['docId'])}.html",
         'isPartOf': {'@type': 'Book', 'name': livre['titleFr'],
                      'url': BASE_URL + f"livres/{livre['slug']}/"},
         'publisher': {'@type': 'Organization',
                       'name': 'Ministère des Habous et des Affaires islamiques — Royaume du Maroc'}},
        _fil_jsonld(segments),
    ])
    og = _og(titre_page, description,
             BASE_URL + f"livres/{livre['slug']}/{url_lecon(lecon['docId'])}.html", typ='article')
    return coquille(esc(titre_page), esc(description), '../../', programme_ar, date_fr, corps,
                    og_html=og, jsonld_html=jsonld)


def page_introduction(livre, suiv, programme_ar, date_fr):
    it = livre['intro']
    if it['htmlFr']:
        contenu = enrober_fdqa(it['htmlFr'])
        contenu = miser_en_page(contenu)          # Z2-105 — structure éditoriale posée au rendu
    else:
        contenu = f'<div class="intro-arabe" dir="rtl" lang="ar">\n{uniformiser_lettres(it["htmlAr"])}\n</div>'
    # Titre h1 garanti sur chaque page d'introduction (accessibilité / hiérarchie)
    # — seulement si le contenu n'en apporte pas déjà un.
    if '<h1' not in contenu.lower():
        titre_h1 = esc(it['titreFr'] or 'Présentation du manuel')
        contenu = f'<h1>{titre_h1}</h1>\n{contenu}'
    fil_niveau = (f'<a href="../../index.html#niveau-{esc(livre["niveauId"])}">{esc(livre["niveauFr"])}</a><span class="sep">›</span>'
                  if livre['niveauId'] else '')
    fil = (f'<nav class="fil"><a href="../../index.html">Accueil</a><span class="sep">›</span>'
           f'{fil_niveau}'
           f'<a href="index.html">{enrober_fdqa(esc(livre["titleFr"]))}</a><span class="sep">›</span>'
           f'<span>{enrober_fdqa(esc(it["titreFr"]))}</span></nav>')
    ancrees = False
    if MODE_COMM != 'lecon' and it.get('comm'):
        contenu, bloc_comm, ancrees = contenu_avec_commentaire(contenu, it['comm'])
    else:
        bloc_comm = ''
    if MODE_COMM == 'commentaire' and bloc_comm:
        corps_centre = bloc_comm
    else:
        corps_centre = (f'<article class="contenu{" avec-notes" if ancrees else ""}">\n{contenu}\n</article>'
                        + (('\n' + bloc_comm) if bloc_comm else ''))
    corps = f"""<main class="lecture{" avec-notes" if ancrees else ""}">
{fil}
{corps_centre}
{html_pn(None, suiv, 'index.html')}
</main>"""
    description = f"Présentation du manuel « {livre['titleFr']} » ({livre['sujetFr']}, {livre['niveauFr']})."
    segments = [('Accueil', BASE_URL)]
    if livre['niveauId']:
        segments.append((livre['niveauFr'] or 'Niveau', BASE_URL + 'index.html#niveau-' + livre['niveauId']))
    segments.append((livre['titleFr'], BASE_URL + f"livres/{livre['slug']}/"))
    segments.append((it['titreFr'] or 'Présentation', BASE_URL + f"livres/{livre['slug']}/introduction.html"))
    jsonld = _ld([
        {'@context': 'https://schema.org', '@type': 'WebPage',
         'name': it['titreFr'] or 'Présentation du manuel',
         'inLanguage': 'fr', 'description': description,
         'url': BASE_URL + f"livres/{livre['slug']}/introduction.html",
         'isPartOf': {'@type': 'Book', 'name': livre['titleFr'],
                      'url': BASE_URL + f"livres/{livre['slug']}/"}},
        _fil_jsonld(segments),
    ])
    og = _og(f"{it['titreFr']} — {livre['titleFr']} | Minhaj", description,
             BASE_URL + f"livres/{livre['slug']}/introduction.html")
    return coquille(f"{esc(it['titreFr'])} — {esc(livre['titleFr'])} | Minhaj",
                    esc(description), '../../', programme_ar, date_fr, corps,
                    og_html=og, jsonld_html=jsonld)


# ---------------------------------------------------------------------------
# Hors-ligne (mono-fichier)
# ---------------------------------------------------------------------------

def polices_inline(depot):
    """Bloc <style> des polices embarquées (base64) pour le hors-ligne, ou None.
    Source : content/fonts/google-fonts.css + fichiers woff2 voisins, récupérés
    une fois par scripts/fetch-polices.py — le build reste hors-ligne."""
    rep = depot / 'content' / 'fonts'
    css = rep / 'google-fonts.css'
    if not css.exists():
        return None
    try:
        texte = css.read_text(encoding='utf-8')
    except Exception:
        return None
    manquants = []

    def remplacer(m):
        nom = m.group(1).rsplit('/', 1)[-1].split('?')[0]
        f = rep / nom
        if not f.exists():
            manquants.append(nom)
            return m.group(0)
        b64 = base64.b64encode(f.read_bytes()).decode('ascii')
        return "src: url(data:font/woff2;base64," + b64 + ") format('woff2');"

    bloc = re.sub(r"src:\s*url\((https://fonts\.gstatic\.com/[^)]+)\)\s*format\('woff2'\)",
                  remplacer, texte)
    if manquants or 'data:font/woff2' not in bloc:
        return None
    return bloc


def page_hors_ligne(livres, programme, css_texte, recherche_js, date_fr, polices=None):
    n_total = sum(len(b['lecons']) for b in livres)
    n_ok = sum(1 for b in livres for l in b['lecons'] if l['ok'])
    pct = round(100 * n_ok / n_total) if n_total else 0
    nom_ar = programme.get('nameAr', 'المنهج النموذجي للتعليم العتيق')
    if polices:
        liens_polices = ('<style id="polices-embarquees">\n' + polices + '\n</style>')
    else:
        liens_polices = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                         '<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700'
                         '&family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600'
                         '&family=Noto+Naskh+Arabic:wght@400;500;700&display=swap" rel="stylesheet">')

    # ---- partie 1 : bibliothèque rangée par cycle puis niveau (cartes -> ancres)
    #      cycles en onglets rétractables, niveaux en sous-onglets imbriqués,
    #      comme l'accueil en ligne
    bibli_html = []
    # ---- partie 2 : sections complètes (leçons transcrites), même rangement
    sections = []
    for i, sec in enumerate(groupes_niveaux(livres), start=1):
        # cartes de la bibliothèque
        niveaux_cartes = []
        blocs_cycle = []
        for nid, nfr, nar, badge, bs in sec['niveaux']:
            cartes_n = [carte_livre(b, f'#livre-{b["slug"]}') for b in bs]
            compte_c = f'{len(bs)} manuel{"s" if len(bs) > 1 else ""}'
            niveaux_cartes.append(
                f'<details class="niveau" id="niveau-{esc(nid)}">\n'
                + html_niveau_tete(nfr, nar, badge, compte_c) + '\n'
                + '<div class="niveau-corps">\n'
                + '<section class="grille">\n' + '\n'.join(cartes_n) + '\n</section>\n'
                + '</div>\n</details>')

            # sections complètes de ce niveau
            n_ok_lv = sum(1 for b in bs for l in b['lecons'] if l['ok'])
            compte_l = (f'{len(bs)} livre{"s" if len(bs) > 1 else ""}'
                        f' · {n_ok_lv} leçons transcrites')
            blocs_cycle.append(
                f'<details class="niveau" id="contenu-niveau-{esc(nid)}">\n'
                + html_niveau_tete(nfr, nar, badge, compte_l) + '\n'
                + '<div class="niveau-corps">\n'
                + '\n'.join(section_livre_hl(b) for b in bs) + '\n</div>\n'
                + '</details>')

        bibli_html.append(
            f'<details class="cycle" id="cycle-{esc(sec["id"])}" data-cycle="{esc(sec["id"])}" style="{style_cycle(sec)}">\n'
            + html_cycle_bande(sec, indice=i) + '\n'
            + '<div class="cycle-corps">\n' + '\n'.join(niveaux_cartes) + '\n</div>\n</details>')

        sections.append(
            f'<details class="cycle" id="contenu-cycle-{esc(sec["id"])}" data-cycle="{esc(sec["id"])}" style="{style_cycle(sec)}">\n'
            + html_cycle_bande(sec) + '\n'
            + '<div class="cycle-corps">\n' + '\n'.join(blocs_cycle) + '\n</div>\n</details>')

    bootstrap = r"""(function(){
function indexDepuisDOM(){
var livres=[],lecons=[];
var secs=document.querySelectorAll('section.livre-hl');
for(var i=0;i<secs.length;i++){
var sec=secs[i];
livres.push({s:sec.getAttribute('data-slug'),t:sec.getAttribute('data-titre'),u:'#'+sec.id});
var arts=sec.querySelectorAll('details.lecon');
for(var j=0;j<arts.length;j++){
var art=arts[j];
lecons.push({b:i,d:art.getAttribute('data-docid'),t:art.getAttribute('data-titre'),
u:'#'+art.id,x:(art.textContent||'').replace(/\s+/g,' ').trim()});
}
}
return {books:livres,lecons:lecons};
}
MinhajRecherche.installerUI({
input:document.getElementById('champ'),
conteneur:document.getElementById('resultats'),
statut:document.getElementById('statut'),
chargerIndex:function(suivant,echec){
try{MinhajRecherche.definirDonnees(indexDepuisDOM());suivant();}
catch(e){if(echec)echec(String(e&&e.message||e));}
}
});
function ouvrirAncetres(el){
var d=el;
while(d){
if(d.tagName==='DETAILS')d.open=true;
d=d.parentElement&&d.parentElement.closest?d.parentElement.closest('details'):null;
}
}
function ouvrirAncre(){
var id=decodeURIComponent((location.hash||'').slice(1));
if(!id)return;
var el=document.getElementById(id);
if(!el)return;
ouvrirAncetres(el);
setTimeout(function(){el.scrollIntoView({behavior:'smooth',block:'start'});},80);
}
window.addEventListener('hashchange',ouvrirAncre);
document.addEventListener('click',function(ev){
var a=ev.target.closest?ev.target.closest('a[href^="#"]'):null;
if(!a)return;
var el=document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
if(el){ouvrirAncetres(el);setTimeout(function(){el.scrollIntoView({behavior:'smooth',block:'start'});},80);}
});
window.addEventListener('beforeprint',function(){
var ds=document.querySelectorAll('details');for(var k=0;k<ds.length;k++)ds[k].open=true;
});
ouvrirAncre();
})();"""

    corps = f"""<main>
<section class="heros" id="accueil">
<p class="surline">Consultation hors connexion — fichier unique</p>
<h1><span class="arabe" dir="rtl" lang="ar">{esc(nom_ar)}</span></h1>
<p class="sous">Toute la collection est embarquée dans ce fichier : sommaires rangés par niveau scolaire, leçons transcrites, recherche. Enregistrez-le et ouvrez-le sans connexion.</p>
<div class="prog"><div class="barre"><span style="width:{pct}%"></span></div>
<p class="compte"><strong>{n_ok} / {n_total}</strong> leçons transcrites · {len(livres)} livres · mise à jour : {date_fr}</p></div>
</section>
{html_recherche()}
<h2 class="hors-ligne-partie">Bibliothèque par niveau scolaire</h2>
{''.join(bibli_html)}
<h2 class="hors-ligne-partie">Leçons transcrites</h2>
{''.join(sections)}
</main>"""

    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Minhaj — consultation hors connexion | {esc(nom_ar)}</title>
<meta name="description" content="Variante mono-fichier du site Minhaj : tous les livres et leçons transcrites embarqués, consultable hors connexion (file://).">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#f5edda">
<meta name="generator" content="minhaj-build {date_fr}">
<link rel="icon" href="{FAVICON}">
{liens_polices}
<style>
{css_texte}
</style>
</head>
<body>
{entete('', nom_ar).replace('href="hors-ligne.html"', 'href="#recherche"').replace('href="index.html"', 'href="#accueil"')}
{corps}
{pied('', date_fr)}
<script>
{recherche_js}
</script>
<script>
{bootstrap}
</script>
{SCRIPT_SW_RACINE}
</body>
</html>
"""


def section_livre_hl(b):
    """Bloc complet d'un livre pour la version hors-ligne (leçons en accordéons)."""
    blocs = []
    if b['intro']:
        it = b['intro']
        contenu = enrober_fdqa(it['htmlFr']) or (f'<div class="intro-arabe" dir="rtl" lang="ar">'
                                                 f'\n{uniformiser_lettres(it["htmlAr"])}\n</div>')
        comm_i, ancrees_i = '', False
        if MODE_COMM != 'lecon' and it.get('comm'):
            contenu, comm_i, ancrees_i = contenu_avec_commentaire(contenu, it['comm'])
        blocs.append(f"""<details class="lecon intro-l" id="lec-{b['slug']}-introduction">
<summary><span class="badge">✦</span><span class="t-ar" dir="rtl" lang="ar">{esc(it['titreAr'])}</span><span class="t-fr">{enrober_fdqa(esc(it['titreFr']))}</span></summary>
<div class="contenu{" avec-notes" if ancrees_i else ""}">
{contenu}
{comm_i}
</div>
</details>""")
    for l in b['lecons']:
        if not l['ok']:
            continue
        cont_l, comm_l, ancrees_l = enrober_fdqa(l['htmlFr']), '', False
        if MODE_COMM != 'lecon' and l.get('comm'):
            cont_l, comm_l, ancrees_l = contenu_avec_commentaire(enrober_fdqa(l['htmlFr']), l['comm'])
        blocs.append(f"""<details class="lecon" id="lec-{b['slug']}-{l['docId']}" data-docid="{esc(l['docId'])}" data-titre="{esc(uniformiser_lettres(l['titleFr'] or l['titleAr']))}">
<summary><span class="badge">{l['num']}</span><span class="t-ar" dir="rtl" lang="ar">{esc(l['titleAr'])}</span><span class="t-fr">{enrober_fdqa(esc(l['titleFr']))}</span></summary>
<div class="contenu{" avec-notes" if ancrees_l else ""}">
{cont_l}
{comm_l}
</div>
</details>""")
    return f"""<section class="section-livre livre-hl" id="livre-{b['slug']}" data-slug="{b['slug']}" data-titre="{esc(uniformiser_lettres(b['titleFr']))}">
<h2><span class="arabe" dir="rtl" lang="ar">{esc(b['titleAr'])}</span> — {enrober_fdqa(esc(b['titleFr']))}</h2>
<p class="meta-l">{esc(b['sujetFr'])} · {esc(b['niveauFr'])} · {sum(1 for l in b['lecons'] if l['ok'])} / {len(b['lecons'])} leçons transcrites · les leçons non transcrites n’apparaissent pas ici (voir le site en ligne).</p>
{''.join(blocs)}
</section>"""


# ---------------------------------------------------------------------------
# Ancien lecteur
# ---------------------------------------------------------------------------

def preparer_ancien_lecteur(texte_spa, prefixe_fetch, lien_retour):
    """Copie de l'ancien lecteur : chemins fetch corrigés + bandeau d'archivage."""
    texte = texte_spa.replace("fetch('content/books/", "fetch('" + prefixe_fetch)
    bandeau = (f'<div class="bandeau">Ancien lecteur (archivé) — le '
               f'<a href="{lien_retour}">site statique complet</a> remplace cette page : '
               f'sommaires par livre, leçons transcrites, recherche globale, version hors connexion.</div>')
    texte = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + bandeau, texte, count=1)
    texte = texte.replace('</head>',
                          '<meta name="robots" content="noindex">\n' + BANDEAU_CSS + '\n</head>', 1)
    return texte


# ---------------------------------------------------------------------------
# 404 / robots / sitemap
# ---------------------------------------------------------------------------

def page_404(css_texte, nom_ar, date_fr, base_url):
    script = r"""(function(){
var dossier=location.pathname.slice(0,location.pathname.lastIndexOf('/')+1);
var sous=dossier.split('/').filter(function(x){return x.length;});
var i=sous.indexOf('minhaj');
var profondeur=(i===-1)?0:(sous.length-i-1);
var pref=profondeur>0?new Array(profondeur+1).join('../'):'./';
var c=document.getElementById('retour');
if(c)c.href=pref+'index.html';
})();"""
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page introuvable — Minhaj</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#f5edda">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=Noto+Naskh+Arabic:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{css_texte}
</style>
</head>
<body>
<div class="bandeau">Erreur 404 — cette adresse n’existe pas sur le site.</div>
<main>
<section class="heros">
<p class="surline">Erreur 404</p>
<h1><span class="arabe" dir="rtl" lang="ar">{esc(nom_ar)}</span></h1>
<div class="ornement" aria-hidden="true"><span></span><i></i><i></i><i></i><span></span></div>
<p class="sous">La page demandée est introuvable. Revenir à l’accueil pour retrouver les 64 livres et leurs leçons transcrites.</p>
<p style="margin-top:20px"><a class="chip chip-lien" id="retour" href="{base_url}" style="font-size:.85rem;padding:8px 20px">← Accueil du Minhaj</a></p>
</section>
</main>
<script>{script}</script>
</body>
</html>
"""


def robots_txt(base):
    return f"""User-agent: *
Allow: /

Sitemap: {base}sitemap.xml
"""


def sitemap_xml(livres, base, date_str):
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
              f'<url><loc>{xescape(base)}</loc><lastmod>{date_str}</lastmod></url>',
              f'<url><loc>{xescape(base)}avancement.html</loc><lastmod>{date_str}</lastmod></url>']
    for b in livres:
        prefixe = f"{xescape(base)}livres/{b['slug']}/"
        lignes.append(f'<url><loc>{prefixe}</loc><lastmod>{date_str}</lastmod></url>')
        if b['intro']:
            lignes.append(f'<url><loc>{prefixe}introduction.html</loc><lastmod>{date_str}</lastmod></url>')
        for l in b['lecons']:
            if l['ok']:
                lignes.append(f'<url><loc>{prefixe}{url_lecon(l["docId"])}.html</loc><lastmod>{date_str}</lastmod></url>')
    lignes.append('</urlset>')
    return '\n'.join(lignes) + '\n'


# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------

def mo_octets(n):
    return f'{n / (1024 * 1024):.1f} Mo'


def main():
    parseur = argparse.ArgumentParser(
        description='Génère le site statique complet du Minhaj dans site/ (Python stdlib).')
    parseur.add_argument('--content', default=None, help='répertoire content/books (défaut : déduit du script)')
    parseur.add_argument('--sortie', default=None, help='répertoire de sortie site/ (défaut : déduit)')
    parseur.add_argument('--base-url', default='https://sounawa.github.io/minhaj/',
                         help='URL publique du site (sitemap, robots)')
    parseur.add_argument('--publier', metavar='RACINE', default=None,
                         help='copie aussi le contenu de site/ à la racine RACINE (publication Pages)')
    parseur.add_argument('--sans-nettoyage', action='store_true',
                         help='ne supprime pas site/ avant génération (débogage)')
    parseur.add_argument('--mode-commentaires', choices=('les-deux', 'lecon', 'commentaire'),
                         default='les-deux',
                         help='affichage des commentaires pédagogiques : les-deux (leçon puis '
                              'commentaire, défaut), lecon (commentaire masqué), commentaire '
                              '(le commentaire remplace la leçon quand il existe ; repli sur la '
                              'leçon sinon)')
    opts = parseur.parse_args()
    globals()['MODE_COMM'] = opts.mode_commentaires

    repertoire_script = Path(__file__).resolve().parent
    depot = repertoire_script.parent
    rep_books = Path(opts.content) if opts.content else depot / 'content' / 'books'
    sortie = Path(opts.sortie) if opts.sortie else depot / 'site'
    base = opts.base_url if opts.base_url.endswith('/') else opts.base_url + '/'
    globals()['BASE_URL'] = base

    # date française
    try:
        from zoneinfo import ZoneInfo
        maintenant = datetime.now(ZoneInfo('Europe/Paris'))
    except Exception:
        maintenant = datetime.now()
    date_fr = maintenant.strftime('%d/%m/%Y').lstrip('0').replace('/0', '/')
    date_str = maintenant.strftime('%Y-%m-%d')
    mois_fr = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
               'août', 'septembre', 'octobre', 'novembre', 'décembre']
    date_fr = f"{maintenant.day} {mois_fr[maintenant.month - 1]} {maintenant.year}"

    manifest_path = depot / 'content' / 'manifest.json'
    manifest = {}
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        except Exception as e:
            print(f'! manifest.json illisible ({e}) — ordre alphabétique de secours')

    avertissements = []
    livres = charger_livres(rep_books, manifest, avertissements)
    if not livres:
        print('!! aucun livre trouvé dans', rep_books)
        return 1
    # statut « traduction savante » par document (registre hand ∪ llm
    # + sous-registre IA-2 en ids qualifiés « livre/docId »)
    registre_savant, registre_ia2, carte_ia = charger_registre_savant(depot, avertissements)
    for b in livres:
        for l in b['lecons']:
            l['savante'] = (l['docId'] in registre_savant
                            or f"{b['slug']}/{l['docId']}" in registre_ia2)
            l['ia'] = carte_ia.get(f"{b['slug']}/{l['docId']}", 'IA-1')
        if b['intro']:
            b['intro']['savante'] = bool(b['intro']['docId']) and (
                b['intro']['docId'] in registre_savant
                or f"{b['slug']}/{b['intro']['docId']}" in registre_ia2)
            b['intro']['ia'] = carte_ia.get(f"{b['slug']}/{b['intro']['docId']}", 'IA-1')
    # commentaires pédagogiques (mission « leçon + commentaire »)
    cartes_comm = charger_commentaires(depot, avertissements)
    n_comm = 0
    for b in livres:
        carte = cartes_comm.get(b['slug'], {})
        for l in b['lecons']:
            l['comm'] = carte.get(l['docId'])
        if b['intro']:
            b['intro']['comm'] = carte.get(b['intro']['docId'] or 'introduction')
        n_comm += sum(1 for l in b['lecons'] if l['comm']) \
            + (1 if b['intro'] and b['intro']['comm'] else 0)
    # cycles ayant au moins un document transcrit -> fragments de l'index
    cycles_frag = sorted({(b['cycle'] or 'autre') for b in livres
                          if b['intro'] or any(l['ok'] for l in b['lecons'])})
    fragments_recherche = [f'recherche/index-{c}.js' for c in cycles_frag]
    programme = manifest.get('program', {})
    nom_ar = programme.get('nameAr', 'المنهج النموذجي للتعليم العتيق')

    # ---- préparation du répertoire
    if sortie.exists() and not opts.sans_nettoyage:
        shutil.rmtree(sortie)
    (sortie / 'assets').mkdir(parents=True, exist_ok=True)

    n_pages = 0
    total_lecons = 0
    total_ok = 0
    total_intro = 0

    # ---- accueil
    page, total_ok, total_lecons = page_accueil(livres, programme, date_fr, fragments_recherche)
    (sortie / 'index.html').write_text(page, encoding='utf-8')
    n_pages += 1
    # ---- page « avancement » (documents faits / restants, par manuel)
    (sortie / 'avancement.html').write_text(
        page_avancement(livres, programme, date_fr), encoding='utf-8')
    n_pages += 1
    total_intro = sum(1 for b in livres if b['intro'])

    # ---- CSS + moteur de recherche
    (sortie / 'assets' / 'style.css').write_text(CSS, encoding='utf-8')
    (sortie / 'recherche.js').write_text(RECHERCHE_JS, encoding='utf-8')

    # ---- index de recherche pré-généré (découpé : titres puis fragments par cycle)
    entrees_books = []
    entrees_lecons = []
    textes_par_cycle = {}
    # Le contenu des commentaires pédagogiques (شرح الدرس) entre dans l'index
    # de recherche (réalisé à R722 — consigné comme amélioration à R721) : les
    # fragments de cycle portent leçon + commentaire, synchrones des pages
    # (rien d'indexé qui ne soit pas affiché — mode 'lecon' exclu).
    avec_comm_index = MODE_COMM != 'lecon'
    for ib, b in enumerate(livres):
        entrees_books.append({'s': b['slug'], 't': b['titleFr'], 'ta': b['titleAr'],
                              'u': f"livres/{b['slug']}/"})
        cyc = b['cycle'] or 'autre'
        if b['intro']:
            it = b['intro']
            xt = it['texte']
            if avec_comm_index:
                tc = texte_commentaire_index(it.get('comm'))
                if tc:
                    xt += ' ' + tc
            entrees_lecons.append({
                'b': ib, 'd': 'introduction',
                't': it['titreFr'], 'ta': it['titreAr'],
                'u': f"livres/{b['slug']}/introduction.html",
                'x': xt,
            })
            textes_par_cycle.setdefault(cyc, []).append(
                {'b': ib, 'd': 'introduction', 'x': xt})
        for l in b['lecons']:
            if not l['ok']:
                continue
            xt = l['texte']
            if avec_comm_index:
                tc = texte_commentaire_index(l.get('comm'))
                if tc:
                    xt += ' ' + tc
            entrees_lecons.append({
                'b': ib, 'd': l['docId'],
                't': l['titleFr'] or l['titleAr'] or f"Leçon {l['num']}",
                'ta': l['titleAr'],
                'u': f"livres/{b['slug']}/{url_lecon(l['docId'])}.html",
                'x': xt,
            })
            textes_par_cycle.setdefault(cyc, []).append(
                {'b': ib, 'd': l['docId'], 'x': xt})
    if sorted(textes_par_cycle) != cycles_frag:
        avertissements.append('cycles sans fragment de texte — incohérence de découpage')
    (sortie / 'recherche').mkdir(exist_ok=True)
    titres_seuls = [{k: v for k, v in e.items() if k != 'x'} for e in entrees_lecons]
    titres_js = ('/* Index léger des titres — pré-généré par scripts/build-site.py — '
                 f'{len(entrees_books)} livres, {len(titres_seuls)} documents (sans texte ; '
                 'les textes arrivent par fragments de cycle). */\n'
                 'window.MINHAJ_INDEX=' +
                 json.dumps({'books': entrees_books, 'lecons': titres_seuls},
                            ensure_ascii=False, separators=(',', ':')) + ';\n')
    (sortie / 'recherche' / 'index-titres.js').write_text(titres_js, encoding='utf-8')
    n_frags = 0
    for cyc in sorted(textes_par_cycle):
        paires = textes_par_cycle[cyc]
        frag_js = (f"/* Fragment de texte complet — cycle {cyc} — {len(paires)} documents — "
                   "pré-généré par scripts/build-site.py. */\n"
                   '(window.MINHAJ_TEXTE=window.MINHAJ_TEXTE||[]).push(' +
                   json.dumps({'cycle': cyc, 'paires': paires},
                              ensure_ascii=False, separators=(',', ':')) + ");\n")
        (sortie / 'recherche' / f'index-{cyc}.js').write_text(frag_js, encoding='utf-8')
        n_frags += 1

    # ---- pages livres / introductions / leçons
    for b in livres:
        rep_livre = sortie / 'livres' / b['slug']
        rep_livre.mkdir(parents=True, exist_ok=True)
        (rep_livre / 'index.html').write_text(page_sommaire_livre(b, nom_ar, date_fr), encoding='utf-8')
        n_pages += 1
        chaine = chaine_navigation(b)
        if b['intro']:
            suiv = chaine[1] if len(chaine) > 1 else None
            (rep_livre / 'introduction.html').write_text(
                page_introduction(b, suiv, nom_ar, date_fr), encoding='utf-8')
            n_pages += 1
        for idx, el in enumerate(chaine):
            if el['type'] != 'lecon':
                continue
            lecon = el['lecon']
            prec = chaine[idx - 1] if idx > 0 else None
            suiv = chaine[idx + 1] if idx + 1 < len(chaine) else None
            (rep_livre / (url_lecon(lecon['docId']) + '.html')).write_text(
                page_lecon(b, lecon, prec, suiv, nom_ar, date_fr), encoding='utf-8')
            n_pages += 1

    # ---- hors-ligne
    bloc_polices = polices_inline(depot)
    page_hl = page_hors_ligne(livres, programme, CSS, RECHERCHE_JS, date_fr, polices=bloc_polices)
    (sortie / 'hors-ligne.html').write_text(page_hl, encoding='utf-8')

    # ---- 404 / robots / sitemap
    (sortie / '404.html').write_text(page_404(CSS, nom_ar, date_fr, base), encoding='utf-8')
    (sortie / 'robots.txt').write_text(robots_txt(base), encoding='utf-8')
    (sortie / 'sitemap.xml').write_text(sitemap_xml(livres, base, date_str), encoding='utf-8')
    (sortie / '.nojekyll').touch(exist_ok=True)

    # ---- ancien lecteur (copie de la SPA d'origine, fetch corrigés)
    # Source : scripts/ancien-lecteur.source.html (copie vierge, pour des
    # reconstructions idempotentes même après publication à la racine) ;
    # à défaut, l'index.html courant s'il est encore l'ancien lecteur.
    spa = depot / 'scripts' / 'ancien-lecteur.source.html'
    texte_spa = None
    if spa.exists():
        texte_spa = spa.read_text(encoding='utf-8')
    else:
        idx_racine = depot / 'index.html'
        if idx_racine.exists() and "fetch('content/books/" in idx_racine.read_text(encoding='utf-8'):
            texte_spa = idx_racine.read_text(encoding='utf-8')
            spa.write_text(texte_spa, encoding='utf-8')
    if texte_spa:
        # depuis site/, content/ est à un niveau : ../content/books/
        (sortie / 'ancien-lecteur.html').write_text(
            preparer_ancien_lecteur(texte_spa, '../content/books/', '../'), encoding='utf-8')
    else:
        avertissements.append('ancien lecteur introuvable — site/ancien-lecteur.html absent')

    # ---- publication à la racine du dépôt (source Pages : main, chemin /)
    n_copies = 0
    if opts.publier:
        racine = Path(opts.publier).resolve()
        if not (racine / 'content').is_dir():
            print(f'!! --publier {racine} : pas de content/ ici, publication annulée')
            return 1
        for chemin in sorted(sortie.rglob('*')):
            cible = racine / chemin.relative_to(sortie)
            if chemin.is_dir():
                cible.mkdir(exist_ok=True)
                continue
            cible.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(chemin, cible)
            n_copies += 1
        if texte_spa:
            # à la racine, les fetch d'origine (content/books/…) sont déjà corrects
            (racine / 'ancien-lecteur.html').write_text(
                preparer_ancien_lecteur(texte_spa, 'content/books/', './'), encoding='utf-8')
        (racine / '.nojekyll').touch(exist_ok=True)
        ancien_index = racine / 'recherche-index.js'
        if ancien_index.exists():
            ancien_index.unlink()

    # ---- rapport
    fichiers_recherche = sorted((sortie / 'recherche').glob('*.js'))
    octets_recherche = sum(p.stat().st_size for p in fichiers_recherche)
    octets_titres = (sortie / 'recherche' / 'index-titres.js').stat().st_size
    taille_hl = (sortie / 'hors-ligne.html').stat().st_size
    print('=== Génération terminée ===')
    n_docs = total_ok + total_intro
    n_sav_docs = (sum(1 for b in livres for l in b['lecons'] if l['ok'] and l['savante'])
                  + sum(1 for b in livres if b['intro'] and b['intro']['htmlFr'] and b['intro']['savante']))
    print(f'livres : {len(livres)} | leçons : {total_lecons} ({total_ok} transcrites) | introductions : {total_intro}')
    print(f'traduction savante : {n_sav_docs} / {n_docs} documents traduits '
          f'({n_docs - n_sav_docs} en attente du cap savant)')
    print(f'commentaires pédagogiques : {n_comm} / {total_lecons + total_intro} documents '
          f'(mode : {MODE_COMM})')
    n_sans_h2 = sum(1 for b in livres for l in b['lecons']
                    if l['ok'] and '<h2' not in l['htmlFr'].lower())
    n_multi_h1 = sum(1 for b in livres for l in b['lecons']
                     if l['ok'] and len(re.findall(r'<h1[\s>]', l['htmlFr'], re.I)) != 1)
    print(f'structure des titres : {n_sans_h2} leçons sans intertitre h2 (chantier éditorial '
          f'P1 — zones IA-2/IA-3) · {n_multi_h1} leçons avec 0 ou 2 h1 (garde-h1 au rendu)')
    if any(_Z105.values()):
        print(f'mise en page posée au rendu (Z2-105) : {_Z105["rubriques"]} intertitres posés '
              f'({_Z105["deux_points"]} deux-points absorbés), {_Z105["listes"]} listes '
              f'd\u2019énumération ({_Z105["items_enum"]} items), {_Z105["cartes_matn"]} cartes '
              f'de textes, {_Z105["citations"]} citations en bloc, {_Z105["numeros"]} numéros '
              f'de matn chiffrés, {_Z105["notes_prod"]} notes de production repliées — '
              f'sources intouchées, intégrité du texte plan contrôlée bloc à bloc')
    # ---- gardes-fou qualité (audit automatique) : artefacts de transcription
    #      qui ne doivent jamais paraître dans une page publiée.
    _motif_incertitude = re.compile(r'\[[\u202f\u00a0 \t]*\?[\u202f\u00a0 \t]*\]')
    _motif_cellule_vide = re.compile(r'<td>\s*</td>')
    _incertitude, _cellules = {}, {}
    for b in livres:
        for l in b['lecons']:
            if not l['ok']:
                continue
            t = (l['htmlFr'] or '') + (l.get('htmlAr') or '')
            n = len(_motif_incertitude.findall(t))
            if n:
                _incertitude[f'{b["slug"]}/{l["docId"]}'] = n
            if l['htmlFr'] and re.search(r'<table[^>]*class="matn-table"', l['htmlFr']) \
                    and _motif_cellule_vide.search(l['htmlFr']):
                _cellules[f'{b["slug"]}/{l["docId"]}'] = len(_motif_cellule_vide.findall(l['htmlFr']))
    if _incertitude:
        print(f'⚠ artefacts d’incertitude [?] restants : {sum(_incertitude.values())} dans '
              f'{len(_incertitude)} document(s) — {", ".join(sorted(_incertitude))}')
    if _cellules:
        print(f'⚠ cellules vides dans des tables de matn : {sum(_cellules.values())} dans '
              f'{len(_cellules)} document(s) — {", ".join(sorted(_cellules)[:8])}')
    if (APPARAT_STATS['blocs'] or APPARAT_STATS['paragraphes'] or APPARAT_STATS['rubriques']
            or APPARAT_STATS['references'] or APPARAT_STATS['paires']):
        print(f'apparat de livraison retiré au rendu : {APPARAT_STATS["blocs"]} blocs autonomes, '
              f'{APPARAT_STATS["paragraphes"]} paragraphes d’entête mixte, '
              f'{APPARAT_STATS["rubriques"]} rubriques de sommaire, '
              f'{APPARAT_STATS["references"]} références croisées, '
              f'{APPARAT_STATS["paires"]} paires dt/dd de livraison '
              f'({APPARAT_STATS["octets"]} caractères) — données sources intouchées')
    print(f'pages HTML : {n_pages} | fichiers copiés à la racine : {n_copies}')
    print(f'index de recherche : {len(entrees_lecons)} documents en {len(fichiers_recherche)} fichiers '
          f'({mo_octets(octets_recherche)} — titres {mo_octets(octets_titres)} + {n_frags} fragments de texte) '
          f'| hors-ligne : {mo_octets(taille_hl)} | '
          f'polices hors-ligne : {"embarquées" if bloc_polices else "Google Fonts (repli)"}')
    if avertissements:
        print(f'avertissements ({len(avertissements)}) :')
        for a in avertissements[:20]:
            print('  -', a)
    return 0


if __name__ == '__main__':
    sys.exit(main())
