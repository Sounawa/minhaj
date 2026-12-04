#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
R787 — Pose hadith-tanawi-3 leçons 27, 28, 29 (modèle hand-set.py, HOME adapté au clone).

- pdf-mut23h2n-27 : htmlFr reconstruit et corrigé (--force — remplace la pose IA-4
  défectueuse ; reprise documentée au worklog R787).
- pdf-mut23h2n-28 : idem (--force).
- pdf-mut23h2n-29 : htmlFr neuf (lāʾiḥa pp.196-199 + fihrist p.200, entrées 1-37 verbatim).
- titleFr des trois leçons raffinés (précédent R783), consignés dans les h1.
- Registre savant « hand » +3 (verrou atomique identique à hand-set.py).
"""

import json
import os
import time

HOME = "/home/z/my-project/minhaj-repo"
REGISTRY = f"{HOME}/scripts-translate/savant-registry.json"
LOCK = REGISTRY + ".lock"

POSES = [
    {
        "docId": "pdf-mut23h2n-27",
        "titleFr": "Les règles du testament (waṣīya)",
        "fichier": "/home/z/my-project/r787/l27-r787.html",
        "force": True,
    },
    {
        "docId": "pdf-mut23h2n-28",
        "titleFr": "Le testament dépassant le tiers et le testament pour un héritier (suite)",
        "fichier": "/home/z/my-project/r787/l28-r787.html",
        "force": True,
    },
    {
        "docId": "pdf-mut23h2n-29",
        "titleFr": "La liste des sources et des références",
        "fichier": "/home/z/my-project/r787/l29-r787.html",
        "force": True,
    },
]

BOOK = "hadith-tanawi-3"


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
    return len(reg["hand"])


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
    print(f"✓ {BOOK} : {n} pose(s) — registre hand → {total}")


if __name__ == "__main__":
    main()
