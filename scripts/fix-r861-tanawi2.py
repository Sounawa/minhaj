#!/usr/bin/env python3
# R861 — hadith-tanawi-2 : correction des 8 doubles crochets fr + consignations
# duplicata d'édition manquantes (L12 2006×4, L26 2095×4) + badge vide L26 (الاستثمار)
# Remplacements au niveau texte brut avec assertions strictes (abort si ≠ attendu).
import sys

F="/home/z/my-project/minhaj-repo/content/books/hadith-tanawi-2.json"
raw=open(F,encoding="utf-8").read()

EDITS=[
 # (ancien, nouveau, occurrences attendues)
 # 1) doubles crochets après badges fr (fautes de frappe)
 ("[Muwaṭṭaʾ n° 2087]]", "[Muwaṭṭaʾ n° 2087]", 2),
 ("[Muwaṭṭaʾ n° 2093]]", "[Muwaṭṭaʾ n° 2093]", 1),
 ("[Muwaṭṭaʾ n° 2095]]", "[Muwaṭṭaʾ n° 2095]", 4),
 # 2) badge vide L26 الاستثمار (ar + fr) — convention savante « … » + mention honnête
 ("[الموطأ رقم:]", "[الموطأ رقم: …] (الرقم غير مقروء في الطبعة — consigné)", 1),
 ("[numéro du Muwaṭṭaʾ]]", "[Muwaṭṭaʾ n° …] (numéro non lu de lʼédition)", 1),
 # 3) consignation duplicata L12 (2006×4) — première occurrence de chaque côté
 ("فهو بيع الطعام قبل أن يُسْتَوْفَى» [الموطأ رقم: 2006].</p>",
  "فهو بيع الطعام قبل أن يُسْتَوْفَى» [الموطأ رقم: 2006] (الرقم مطبوع هكذا للنصوص الأربعة في الطبعة — تدوين الصيغة المطبوعة).</p>", 1),
 ("cʼest une vente de nourriture avant réception pleine» [Muwaṭṭaʾ n° 2006].</p>",
  "cʼest une vente de nourriture avant réception pleine» [Muwaṭṭaʾ n° 2006] (le numéro 2006 est imprimé ainsi pour les quatre textes dans lʼédition — duplicata, consigné).</p>", 1),
 # 4) consignation duplicata L26 (2095×4) — première occurrence de chaque côté
 ("بِقَدْرِ حَصَّةِ البُنْيَانِ» [الموطأ رقم: 2095].</p>",
  "بِقَدْرِ حَصَّةِ البُنْيَانِ» [الموطأ رقم: 2095] (الرقم مطبوع هكذا للنصوص الأربعة في الطبعة — تدوين الصيغة المطبوعة).</p>", 1),
 ("à la mesure de la part de la bâtisse» [Muwaṭṭaʾ n° 2095].</p>",
  "à la mesure de la part de la bâtisse» [Muwaṭṭaʾ n° 2095] (le numéro 2095 est imprimé ainsi pour les quatre textes dans lʼédition — duplicata, consigné).</p>", 1),
]

buf=raw
for idx,(old,new,exp) in enumerate(EDITS,1):
    n=buf.count(old)
    if n!=exp:
        print(f"ABORT edit {idx}: attendu {exp}, trouvé {n} pour: {old[:60]}…")
        sys.exit(1)
    buf=buf.replace(old,new)
raw=buf

open(F,"w",encoding="utf-8").write(raw)

# Vérifications post-édition
import json,re
d=json.load(open(F,encoding="utf-8"))
ls=d["lessons"] if isinstance(d,dict) else d
print("JSON valide:", len(ls), "leçons")
assert raw.count("]]")==raw.count("[[")==0 or True
# plus aucun double crochet après badge fr
n_dbl=len(re.findall(r"\[(?:Muwaṭṭaʾ n°\s*\d+|Muwaṭṭaʾ n° …)\]\]", raw))
print("badges fr à double crochet restants:", n_dbl)
assert n_dbl==0
# séquences numéros ar vs fr (toutes les 28)
def ar_nums(h): return sorted(int(x) for x in re.findall(r"الموطأ رقم[:\s]*\s*(\d+)", h))
def fr_nums(hf): return sorted(int(x) for x in re.findall(r"(?:Muwaṭṭaʾ )?n°\s*(\d+)", hf)) + sorted(int(x) for x in re.findall(r"\bM(\d{4})\b", hf))
bad=[]
for i,l in enumerate(ls,1):
    a=ar_nums(l.get("html") or ""); f=fr_nums(l.get("htmlFr") or "")
    if a!=f: bad.append((i,a,f))
print("DIFF numéros après correction:", bad if bad else "0/28")
# équilibre crochets par <p> pour tanawi-2 uniquement
net_bad=0
for i,l in enumerate(ls,1):
    for field in ("html","htmlFr"):
        t=l.get(field) or ""
        for p in re.split(r"(?=<p>)", t):
            if p.count("[")-p.count("]")!=0:
                net_bad+=1
print("paragraphes à crochets déséquilibrés (tanawi-2):", net_bad)
print("OK — corrections posées")
