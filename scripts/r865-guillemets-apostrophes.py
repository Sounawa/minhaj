#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R865 — hadith-tanawi-2 : correction des défauts durs typographiques des poses R850+/R857
#   (a) 23 insertions de « + 2 suppressions de » parasites (référence : structure des pages AR)
#   (b) 793 apostrophes droites ' → ʼ (U+02BC) dans les htmlFr des 8 leçons concernées
# Tout au niveau du texte brut (diff minimal, convention R862) ; assertions strictes.
import json, re, sys

F = "/home/z/my-project/minhaj-repo/content/books/hadith-tanawi-2.json"
raw = open(F, encoding="utf-8").read()

# ---------- (a) GUILLEMETS ----------
EDITS = [
 # L13 p34 — continuation du propos de Mālik (matn 2011 : «ولابأس بصبرة الحنطة…» + وذلك أنه…)
 ("main contre main» — et cela parce que le blé ne sʼachète pas",
  "main contre main» — « et cela parce que le blé ne sʼachète pas", 1),
 # L14 p25 — continuation matn 2015 (وبيع الطعام قبل أن يستوفى نهى عنه رسول الله ﷺ)
 ("une vente». Et la vente de nourriture avant réception pleine ne licite pas",
  "une vente». « Et la vente de nourriture avant réception pleine ne licite pas", 1),
 # L14 p43 — citation ʿUmar (فليبع كيف شاء الله وليمسك كيف شاء الله)
 ("cela est lʼinvité de ʿUmar : quʼil vende comme Dieu veut",
  "cela est lʼinvité de ʿUmar : « quʼil vende comme Dieu veut", 1),
 # L17 p17 — continuation matn 2034 (قال أبو الزناد…)
 ("contre viande». Abū az-Zinād dit : je dis à Saʿīd",
  "contre viande». « Abū az-Zinād dit : je dis à Saʿīd", 1),
 # L18 p6 — شرح مالك matn 2040 (قال مالك: وتفسير ذلك…)
 ("vente et avance». Mālik a dit : son exposition",
  "vente et avance». « Mālik a dit : son exposition", 1),
 # L18 p8 — » parasite : وَكَرِهَ ذَلِكَ = narration, hors discours cité
 ("argent contre argent» — et il réprouva cela» [Muwaṭṭaʾ n° 2042]",
  "argent contre argent» — et il réprouva cela [Muwaṭṭaʾ n° 2042]", 1),
 # L18 p22 — idem, même passage en Analyse
 ("argent contre argent» — et il réprouva cela».</p>",
  "argent contre argent» — et il réprouva cela.</p>", 1),
 # L19 p33 — continuation matn 2050 (وزيادة شيء من الأشياء إلى أجل فهو ربا)
 ("contre son semblable» — accroissement dʼune chose à terme est ribā»",
  "contre son semblable» — « accroissement dʼune chose à terme est ribā»", 1),
 # L20 p18 — citation matn 2054 (قال مالك في رجل اشترى…)
 ("du chapitre : Mālik dit, dʼun homme qui acheta dʼun homme une marchandise pour un dinar au comptant",
  "du chapitre : « Mālik dit, dʼun homme qui acheta dʼun homme une marchandise pour un dinar au comptant", 1),
 # L20 p18 — citation matn 2056 (وكذلك ما قال مالك في رجل…)
 ("[Muwaṭṭaʾ n° 2054]. De même ce que dit Mālik dʼun homme qui dit à un homme",
  "[Muwaṭṭaʾ n° 2054]. « De même ce que dit Mālik dʼun homme qui dit à un homme", 1),
 # L20 p21 — citation matn 2053 (أنه بلغه أن القاسم بن محمد سئل…)
 ("le Muwaṭṭaʾ de Mālik — quʼil lui parvint que al-Qāsim b. Muḥammad fut interrogé",
  "le Muwaṭṭaʾ de Mālik — « quʼil lui parvint que al-Qāsim b. Muḥammad fut interrogé", 1),
 # L20 p21 — citation matn 2055 (ومثله قول مالك في رجل…)
 ("[Muwaṭṭaʾ n° 2054]. Pareil le dire de Mālik dʼun homme qui acheta",
  "[Muwaṭṭaʾ n° 2054]. « Pareil le dire de Mālik dʼun homme qui acheta", 1),
 # L20 p33 — citation matn 2063 (قال مالك: إنما أن بيع رجل من رجل…)
 ("Mālik a dit : cʼest seulement la vente dʼun homme dʼun homme",
  "Mālik a dit : « cʼest seulement la vente dʼun homme dʼun homme", 1),
 # L21 p6 — contenu du matn 2064 (أَنَّ رَسُولَ اللهِ ﷺ نَهَى…)
 ("dʼAbū Hurayra, que le Messager de Dieu ﷺ a interdit la vente de mulāmasa",
  "dʼAbū Hurayra, « que le Messager de Dieu ﷺ a interdit la vente de mulāmasa", 1),
 # L23 p9 — contenu du matn 2076 (قُلْتُ لَهُ…) — item 4)
 ("<p>4) Je lui dis; sʼil jure",
  "<p>4) « Je lui dis; sʼil jure", 1),
 # L23 p24 — même matn en Traduction des rapporteurs
 ("<p>Je lui dis; sʼil jure",
  "<p>« Je lui dis; sʼil jure", 1),
 # L24 p10 + p26 — continuation matn 2086 (ولكن اشتراء ذلك غرر…) ×2
 ("la dette»... mais lʼachat de cela est gharar",
  "la dette»... « mais lʼachat de cela est gharar", 2),
 # L24 p19 — citation matn 2087 (أَنَّ حُرْمَ بْنِ حَفْصٍ…)
 ("b. Ḥurm — que Ḥurm b. Ḥafṣ, par lʼisnād",
  "b. Ḥurm — « que Ḥurm b. Ḥafṣ, par lʼisnād", 1),
 # L24 p27 — citation matn 2086 en section b (paragraphe cité entier fermé par le » final)
 ("<p>acheter une dette détenue par quelquʼun sur un autre",
  "<p>« acheter une dette détenue par quelquʼun sur un autre", 1),
 # L25 p6 — contenu du matn 2088 (أَنَّهُ لَا بَأْسَ…)
 ("Mālik a dit : il nʼy a point de mal à la société",
  "Mālik a dit : « il nʼy a point de mal à la société", 1),
 # L25 p7 — continuation matn 2090 (حين قال انفض عني…)
 ("se tient point» — au moment où il dit : dégage-moi et je te la vends; et cela nʼest quʼune avance quʼil lui fait... — il est du genre",
  "se tient point» — « au moment où il dit : dégage-moi et je te la vends; et cela nʼest quʼune avance quʼil lui fait... — il est du genre", 1),
 # L25 p25 — même matn 2090 en Analyse
 ("se tient point» au moment où il dit : dégage-moi et je te la vends; et cela nʼest quʼune avance quʼil lui fait — la lui vendre»",
  "se tient point» « au moment où il dit : dégage-moi et je te la vends; et cela nʼest quʼune avance quʼil lui fait — la lui vendre»", 1),
 # L26 p17 — continuation du texte cité (وإنما الذي ابتاعه…)
 ("à son corps»; et le acheteur — le propriétaire de lʼobjet y égale les créanciers»",
  "à son corps»; « et le acheteur — le propriétaire de lʼobjet y égale les créanciers»", 1),
 # L28 p8 — commentaire de Mālik (قال مالك: [تفسير] قول رسول الله ﷺ…)
 ("de dattes». Mālik a dit : [le sens] de la parole du Messager de Dieu ﷺ",
  "de dattes». « Mālik a dit : [le sens] de la parole du Messager de Dieu ﷺ", 1),
]

ok = True
for i, (old, new, exp) in enumerate(EDITS, 1):
    n = raw.count(old)
    if n != exp:
        print(f"ABORT edit {i}: attendu {exp}, trouvé {n} pour: {old[:70]}…")
        ok = False
if not ok:
    sys.exit(1)
for old, new, exp in EDITS:
    raw = raw.replace(old, new)
print(f"Guillemets : {len(EDITS)} edits posés (25 marques corrigées)")

# ---------- (b) APOSTROPHES ----------
SPAN_OR_TAG = re.compile(
    r'<span[^>]*(?:dir="rtl"|lang="ar")[^>]*>.*?</span>'
    r'|<(script|style)[^>]*>.*?</\1>'
    r'|<[^>]+>', flags=re.S)

AP_DOCS = ["pdf-hadtan2-1","pdf-hadtan2-2","pdf-hadtan2-3","pdf-hadtan2-8","pdf-hadtan2-9",
           "pdf-hadtan2-22","pdf-hadtan2-27","pdf-hadtan2-28"]

d = json.loads(raw)
docs = {x["docId"]: x for x in ([d.get("intro")] if d.get("intro") else []) + d["lessons"]}
total = 0
for docId in AP_DOCS:
    v_old = docs[docId]["htmlFr"]
    parts, pos, n = [], 0, 0
    for m in SPAN_OR_TAG.finditer(v_old):
        seg = v_old[pos:m.start()]
        n += seg.count("'")
        parts.append(seg.replace("'", "\u02BC"))
        parts.append(m.group(0))
        pos = m.end()
    seg = v_old[pos:]
    n += seg.count("'")
    parts.append(seg.replace("'", "\u02BC"))
    v_new = "".join(parts)
    esc_old = json.dumps(v_old, ensure_ascii=False)
    esc_new = json.dumps(v_new, ensure_ascii=False)
    c = raw.count(esc_old)
    if c != 1:
        print(f"ABORT apostrophes {docId}: valeur old trouvée ×{c} dans le brut")
        sys.exit(1)
    raw = raw.replace(esc_old, esc_new)
    total += n
    print(f"  {docId}: {n} apostrophes → ʼ")
print(f"Apostrophes : {total} remplacées")
assert total == 793, f"attendu 793, trouvé {total}"

# ---------- écriture + validations ----------
open(F, "w", encoding="utf-8").write(raw)
json.load(open(F, encoding="utf-8"))
print("JSON valide — écriture OK")
