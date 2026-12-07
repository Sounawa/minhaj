#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R792 — pose taqtit-tanawi-2 leçon 1 (modèle r787-pose.py, HOME adapté).

- pdf-mut23h30-500 : htmlFr neuf (leçon 1 طرق علم التوقيت, pp.12-18 du livre
  officiel 2022 التوقيت من منظومة عمدة أهل الثبت — source nouvelle, voir R792).
- registre scripts-translate/savant-registry.json hand += 1 → 1194
  + miroir racine savant-registry.json resynchronisé octet pour octet.
- badge « Par IA-x » : IA-1 par défaut (aucune revendication IA-2/IA-3 requise).
"""
import json
import os
import time

HOME = "/home/z/my-project/minhaj-repo"
REGISTRY = f"{HOME}/scripts-translate/savant-registry.json"
MIRROR = f"{HOME}/savant-registry.json"
LOCK = REGISTRY + ".lock"

POSES = [
    {
        "docId": "pdf-mut23h30-500",
        "titleFr": "Les méthodes de la science du calcul des temps (tawqīt)",
        "fichier": "/home/z/my-project/r792/l01-r792.html",
        "force": False,
    },
]
BOOK = "taqtit-tanawi-2"


def purge_stale_lock():
    try:
        if time.time() - os.path.getmtime(LOCK) > 90:
            os.rmdir(LOCK)
            print("⚠︎ verrou périmé purgé")
    except OSError:
        pass


def acquire_lock():
    purge_stale_lock()
    for _ in range(40):
        try:
            os.mkdir(LOCK)
            return
        except OSError:
            time.sleep(0.25)
    raise RuntimeError("verrou registre occupé")


def pose():
    path = f"{HOME}/content/books/{BOOK}.json"
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    total = 0
    for p in POSES:
        html = open(p["fichier"], encoding="utf-8").read().strip()
        n = 0
        for l in data.get("lessons", []):
            if str(l.get("docId")) != p["docId"]:
                continue
            old = str(l.get("htmlFr") or "").strip()
            if old and old != html and not p["force"]:
                raise SystemExit(
                    f"✗ GARDE-DOUBLON : {BOOK}/{p['docId']} déjà livré "
                    f"({len(old)} car ≠ {len(html)} car) — --force requis.")
            l["htmlFr"] = html
            l["titleFr"] = p["titleFr"]
            n += 1
        if n == 0:
            raise SystemExit(f"✗ docId {p['docId']} introuvable dans {BOOK}")
        total += n
        print(f"  ✓ {p['docId']}: {n} emplacement(s) htmlFr ({len(html)} car) + titleFr « {p['titleFr']} »")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)
    return total


def registre():
    with open(REGISTRY, encoding="utf-8") as fh:
        reg = json.load(fh)
    reg.setdefault("hand", [])
    for p in POSES:
        if p["docId"] not in reg["hand"]:
            reg["hand"].append(p["docId"])
    tmp = REGISTRY + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(reg, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, REGISTRY)
    # miroir racine : resynchronisation octet pour octet
    data = open(REGISTRY, "rb").read()
    with open(MIRROR, "wb") as fh:
        fh.write(data)
    return len(json.loads(open(REGISTRY, encoding="utf-8").read())["hand"])


def main():
    acquire_lock()
    try:
        n = pose()
        total = registre()
    finally:
        try:
            os.rmdir(LOCK)
        except OSError:
            pass
    print(f"✓ {BOOK} : {n} pose(s) — registre hand → {total} (miroir racine resynchronisé)")


if __name__ == "__main__":
    main()
