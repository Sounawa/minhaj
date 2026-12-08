#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R794 — pose taqtit-tanawi-2 leçon 3 (modèle r793-pose.py).

- pdf-mut23h30-502 : htmlFr neuf (leçon 3 كيفية التعامل مع اللوغاريتم, pp.26-36).
- registre scripts-translate/savant-registry.json hand += 1 → 1196
  + miroir racine savant-registry.json resynchronisé octet pour octet.
"""
import json, os, time

HOME = "/home/z/my-project/minhaj"
REGISTRY = f"{HOME}/scripts-translate/savant-registry.json"
MIRROR = f"{HOME}/savant-registry.json"
LOCK = REGISTRY + ".lock"

POSES = [{
    "docId": "pdf-mut23h30-502",
    "titleFr": "L'usage des logarithmes",
    "fichier": "/home/z/my-project/r794/l03-r794.html",
    "force": False,
}]
BOOK = "taqtit-tanawi-2"


def pose():
    path = f"{HOME}/content/books/{BOOK}.json"
    data = json.load(open(path, encoding="utf-8"))
    n = 0
    for p in POSES:
        html = open(p["fichier"], encoding="utf-8").read().strip()
        for l in data.get("lessons", []):
            if str(l.get("docId")) != p["docId"]:
                continue
            old = str(l.get("htmlFr") or "").strip()
            if old and old != html and not p["force"]:
                raise SystemExit(f"✗ GARDE-DOUBLON : {BOOK}/{p['docId']} déjà livré ({len(old)} car ≠ {len(html)} car)")
            l["htmlFr"] = html
            l["titleFr"] = p["titleFr"]
            n += 1
        if n == 0:
            raise SystemExit(f"✗ docId {p['docId']} introuvable dans {BOOK}")
        print(f"  ✓ {p['docId']}: pose neuve ({len(html)} car) + titleFr « {p['titleFr']} »")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)
    return n


def registre():
    reg = json.load(open(REGISTRY, encoding="utf-8"))
    reg.setdefault("hand", [])
    for p in POSES:
        if p["docId"] not in reg["hand"]:
            reg["hand"].append(p["docId"])
    tmp = REGISTRY + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(reg, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, REGISTRY)
    with open(MIRROR, "wb") as fh:
        fh.write(open(REGISTRY, "rb").read())
    return len(reg["hand"])


def main():
    for _ in range(40):
        try:
            os.mkdir(LOCK); break
        except OSError:
            time.sleep(0.25)
    try:
        n = pose()
        total = registre()
    finally:
        try: os.rmdir(LOCK)
        except OSError: pass
    print(f"✓ {BOOK} : {n} pose(s) — registre hand → {total}")


if __name__ == "__main__":
    main()
