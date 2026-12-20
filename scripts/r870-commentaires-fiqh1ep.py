#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R870 bis — commentaires fiqh-1ep : tirets cadratins du texte FR → virgule
# (même règle que le livre : les textes du bandeau « L'essentiel », points,
#  explications, vocabulaire et notes sont lus en page de leçon)
import json, re, sys

F = "/home/z/my-project/minhaj-repo/content/commentaires/fiqh-1ep.json"
d = json.load(open(F, encoding="utf-8"))

stats = {"dash": 0, "dash_suite": 0, "apos": 0, "champs": 0}

def fix_txt(t):
    if not isinstance(t, str) or "—" not in t and "’’" not in t and "''" not in t:
        return t, 0
    n = t.count("\u2014")
    # « — suite » → « (suite) »
    t = re.sub(r"\s+\u2014\s+suite\b", " (suite)", t)
    # « —, » / « , — »
    t = re.sub(r"\s+\u2014,\s+", ", ", t)
    t = re.sub(r"\s+,\s+\u2014\s+", ", ", t)
    # tiret pendu en fin de chaîne
    t = re.sub(r"(?:\s|\u00a0)+\u2014\s*$", "", t)
    # tiret générique
    t = re.sub(r"(?:\s|\u00a0)+\u2014(?:\s|\u00a0)+", ", ", t)
    # collage résiduel
    t = re.sub(r"[a-zà-ÿ\u2019]\u2014\s", ", ", t)
    t = re.sub(r"\s\u2014[a-zà-ÿ]", ", ", t)
    # nettoyage
    t = re.sub(r",\s*,+", ", ", t)
    t = re.sub(r",\s*([;:».!?])", r" \1", t)
    t = re.sub(r"«\s*,\s*", "« ", t)
    t = re.sub(r"[ \t]{2,}", " ", t)
    n2 = t.count("\u2014")
    stats["dash"] += n - n2
    # apostrophes dédoublées
    k = len(re.findall(r"[\u2019\u02bc\u0027][\u2019\u02bc\u0027]", t))
    if k:
        t = re.sub(r"([\u2019\u02bc\u0027])[\u2019\u02bc\u0027]+", r"\1", t)
        stats["apos"] += k
    return t, n

def walk(o):
    """applique fix_txt à toute chaîne (les champs ar ne contiennent pas de — fr…)"""
    if isinstance(o, str):
        t, n = fix_txt(o)
        if n: stats["champs"] += 1
        return t
    if isinstance(o, list):
        return [walk(x) for x in o]
    if isinstance(o, dict):
        return {k: walk(v) for k, v in o.items()}
    return o

d2 = walk(d)
# contrôle : plus aucun — dans les champs de texte FR (resume, points, explication, vocabulaire, notes)
resid = 0
def scan(o):
    global resid
    if isinstance(o, str):
        resid += o.count("\u2014")
    elif isinstance(o, list):
        for x in o: scan(x)
    elif isinstance(o, dict):
        for v in o.values(): scan(v)
scan(d2)
print("STATISTIQUES :", stats)
print("tirets résiduels dans les commentaires :", resid)
if resid:
    print("ABORT : tirets résiduels"); sys.exit(1)
json.dump(d2, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("JSON commentaires réécrit")
