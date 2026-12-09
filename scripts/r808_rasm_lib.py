#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — lib de pose rasm-wa-dabt-6ep (livraison IA-4 nettoyée).

Nettoyage appliqué à la matière IA-4 :
  - html (arabe) : chaque balise [A REMPLACER : ...] devient une balise arabe honnête
    conservant l'information de place et clos par « — A REMPLACER » (convention taqtit/fikr) ;
    une balise d'en-tête de présentation est ajoutée sous le h1.
  - htmlFr : chaque [A REMPLACER : ...] devient une mention honnête « (à consigner : ...) »
    ; le paragraphe « Bays du matn » devient une mention de consignation sans balise ;
    rubrique « Ce qu'il faut retenir » ajoutée ; aucune invention de contenu.
Corrections factuelles IA-1 (consignées au worklog R808) :
  - L01 : iʿrāb du verset al-ʿAlaq 18 — الزَّبَانِيَةَ → الزَّبَانِيَةِ (annexion).
  - L06 : garble français « ou mains en mouvement » → « ou d'une lettre voyellée ».
  - L07 : garble français « dans la leçon en rond » → « lors de la lecture en rond ».
  - L28 : artefact arabe « «النهضة? بل: الاستقصا» » → « «الاستقصا» » (l'artefact
    d'hésitation de l'IA-4 est retiré ; la liste française ne le portait pas).
"""
import json, io, re

REPO = "/home/z/my-project/minhaj"

MARKER_RASM = ("[عرض مؤقت مُعاد صياغته من شرح «بهجة النظر والعيان» (طبعة معكول 2022) ومن تقليد الرسم المغربي "
               "المقروء في الشرح — تُستبدل أبيات المتن والمواضع الرسمية بنص الكتاب المدرسي الرسمي "
               "عند استخراجه من النسخة الممسوحة ضوئيًا — A REMPLACER]")

NOTE_RASM = ("Le texte officiel du manuel étant acquis sous forme de scan sans couche texte, la matière de la leçon "
             "est dressée d’après le commentaire Bahjat al-naẓar wa-l-ʿiyān (édition Maʿkūl 2022) et la tradition du "
             "rasm maghrébin qu’il discute ; les bays du matn et les recensements officiels marqués au fil du cours "
             "restent à consigner depuis la source imprimée — aucun texte restitué de mémoire.")

RESERVE = ("Réserves de consignation : les bays du matn et les recensements officiels signalés au fil de la leçon "
           "restent à recueillir du fascicule officiel (scan local de 130 pages, sans couche texte) ou de l’édition "
           "Maʿkūl 2022 ; aucun vers ni liste n’est restitué de mémoire, aucun exemple non vérifié n’est avancé.")

FIXES_AR = [
    ("﴿سَنَدْعُ الزَّبَانِيَةَ﴾", "﴿سَنَدْعُ الزَّبَانِيَةِ﴾"),
    ("«النهضة? بل: الاستقصا»", "«الاستقصا»"),
]
FIXES_FR = [
    ("ou mains en mouvement", "ou d’une lettre voyellée"),
    ("dans la leçon en rond", "lors de la lecture en rond"),
]

BAL_TAG_AR = " — يُستبدل نصًّا من المصدر عند توافره — A REMPLACER]"

# Rubriques « Ce qu'il faut retenir » (3 items par leçon), rédigées IA-1 sur la matière IA-4.
RETENIR = {
 "pdf-mut23h3a-652": [
  "Le wāw est élidé du rasm pour deux motifs : le contentement par la ḍamma dans les lexèmes d’usage abondant, et la rencontre de deux wāw jumeaux dans un même mot.",
  "Témoins du muṣḥaf : au verset 11 de la sourate 17, yazʿ est écrit sans wāw — contentement par la ḍamma du dāl ; au verset 18 de la sourate 96, sanadʿ de même.",
  "Pratique maghrébine : le wāw élidé d’origine est restitué en rouge sur la tablette, le rasm du muṣḥaf restant tel quel ; l’additif n’est pas restitué.",
 ],
 "pdf-mut23h3a-653": [
  "L’élision du nūn repose sur un seul motif : la rencontre de deux nūn dans un mot dont le second est additif — on se contente d’un seul, par répulsion pour la succession des deux graphies.",
  "Chapitre étroit aux lieux recensés par le poème ; le commentaire précise pour chacun le mode de restitution en rouge à la leçon.",
  "À la tablette : la graphie du muṣḥaf est conservée telle quelle et le nūn élidé est restitué en rouge à l’écrit.",
 ],
 "pdf-mut23h3a-654": [
  "Quand le lām se répète dans un mot dont une occurrence est additive, l’écriture suit le quantum du rasm ʿuthmānī : le nom divin s’écrit avec deux lām sans alif intermédiaire.",
  "Le lām de génitif joint au nom divin se réduit à deux lām en ligne — verset 2 de la sourate 1 ; l’alif après le premier lām du nom divin est élidée dans le rasm.",
  "Motifs : l’allègement et la répulsion pour la triple succession d’une même graphie — fait reçu des muṣḥaf, sans analogie.",
 ],
 "pdf-mut23h3a-655": [
  "Le hamza initial s’écrit sur l’alif quelle que soit sa voyelle ; la voyelle apparaît dans la vocalisation, non par changement de siège.",
  "À la kasra, la vocalisation maghrébine marque l’inclinaison — verset 7 de la sourate 17 ; témoins de l’ouverture et de la ḍamma : mêmes verset 7 de la sourate 17 et verset 5 de la sourate 2.",
  "Les initiales qui dérogent au canon chez le réputé sont gardées sur leur forme reçue — le matn les signale.",
 ],
 "pdf-mut23h3a-656": [
  "Le hamza ḍammé, ou quiescent précédé d’une lettre ḍammée, est figuré en wāw — verset 7 de la sourate 17, le hamza ḍammé après sīn quiescente tracé sur le wāw.",
  "Des lexèmes limités perdent leur hamza au voisinage d’une quiescente — lieux gardés comme rasm, signalés en rouge à la leçon.",
  "Figurer en wāw n’est pas écrire un wāw libre supplémentaire : le wāw est siège du hamza, non lettre additive indépendante.",
 ],
 "pdf-mut23h3a-657": [
  "Le hamza qui vient après l’alif n’est pas figuré sur un siège : il est tracé sur la ligne, au milieu comme à la fin du mot.",
  "Témoins vérifiés : au verset 153 de la sourate 4 (milieu du mot) et au verset 60 de la sourate 5 (fin du mot).",
  "Justification : l’alif a une forme autonome qui ne supporte pas de siège ; ce qui déroge chez le réputé est signalé par le matn.",
 ],
 "pdf-mut23h3a-658": [
  "Le hamza quiescent médian après lettre voyellée est figuré selon la voyelle prépondérante — verset 153 de la sourate 4, quiescent après sīn quiescente tracé sur la ligne.",
  "Le hamza quiescent final s’écrit sur la ligne à l’arrêt, prononcé comme une hāʾ lors de la lecture en rond.",
  "Les Arabes ont subordonné le siège du hamza à la voyelle prépondérante entre la sienne et celle de la précédente.",
 ],
 "pdf-mut23h3a-659": [
  "Le hamza final élevé par la ḍamma est figuré en wāw, son rasm épousant la forme voisine de la ḍamma.",
  "Chapitre étroit aux lieux limités que le commentaire recense, avec la conduite à l’arrêt et à la liaison.",
  "Même canon que la leçon cinq : la ḍamma appelle le wāw ; le final élevé est maintenu sur ce canon chez le réputé.",
 ],
 "pdf-mut23h3a-660": [
  "Voyelles accordées → siège compagne : ouverture sur l’alif, kasra sur le yāʾ, ḍamma sur le wāw.",
  "Voyelles différentes → siège sur la plus forte ; la kasra est la plus forte selon le canon déployé dans les sièges.",
  "Témoin vérifié : au verset 153 de la sourate 4, le hamza ouvert après sīn ouverte est figuré alif.",
 ],
 "pdf-mut23h3a-661": [
  "Forme fine à trois éléments : une kasra avant le hamza, une ḍamma sur lui, et le wāw du pluriel après lui.",
  "La voyelle prépondérante l’emporte dans la figuration, tout en ménageant le wāw du pluriel pour que la lettre ne se prête pas à confusion.",
  "Chapitre parmi les plus fins de la figuration, aux rares lieux, détaillé au matn.",
 ],
 "pdf-mut23h3a-662": [
  "Quand la prescription de la voyelle produirait une forme voisine d’une autre dans la ligne, le souci de distinction l’emporte chez le réputé.",
  "Le matn consacre à ces lieux des bays avec l’orientation de leur graphie.",
  "Motif : écarter l’équivoque — la lettre est l’instrument de la réception, et ce qui s’y prête à confusion suit les voies de distinction les plus assurées.",
 ],
 "pdf-mut23h3a-663": [
  "Quand deux hamza se rencontrent dans un mot, le rasm représente les deux formes par évidence : le premier hamza sur la ligne, le second représenté par l’alif.",
  "Témoin vérifié à toutes les pages de lecture : au verset 14 de la sourate 2, le premier hamza est sur la ligne et le second figuré alif, sans deux hamza voisins.",
  "La seconde forme est le plus souvent un madd ; les lieux joints à l’alif-lām de définition et aux yāʾ d’annexion sont détaillés au commentaire.",
 ],
 "pdf-mut23h3a-664": [
  "Le hamza de liaison n’est prononcé que séparé de ce qui précède ; lié, sa prononciation tombe et sa marque — l’alif arquée — demeure dans le rasm.",
  "Ses lieux : l’alif-lām de définition (sourate 2, verset 2) ; l’impératif du trilitère nu (sourate 96, verset 1) ; l’impératif augmenté de quatre lettres et au-delà (sourate 2, verset 61) ; et la série des noms nommés.",
  "Motif : hamza léger d’emploi et abondant en rotation — la ligne le réduit à la marque de l’alif arquée, sans forme de hamza entière.",
 ],
 "pdf-mut23h3a-665": [
  "L’alif-lām de liaison jointe aux pronoms relatifs et aux noms fixes garde une graphie pareille.",
  "Des lieux gardés à la coupure malgré l’identité de forme, pour le différé de sens — telle la distinction entre le relatif et ses consœurs chez le réputé.",
  "Travail de la leçon : l’alif de liaison porte l’arc et le hamza lié est repris en rouge à la dictée d’enseignement, le rasm demeurant tel quel.",
 ],
 "pdf-mut23h3a-666": [
  "L’alif séparative suit le wāw du pluriel dans les verbes : graphique et non prononcée — verset 61 de la sourate 2, verset 7 de la sourate 59 à deux reprises, verset 153 de la sourate 4.",
  "Des lexèmes reçoivent une alif adhésive par rasm purement reçu, recensés par le matn.",
  "Les alif de l’arrêt s’ajoutent en fin de mot à l’arrêt et non à la liaison — leur fixation chez les Maghrébins est détaillée.",
 ],
 "pdf-mut23h3a-667": [
  "À l’arrêt sur un verbe terminé par le wāw du pluriel : silence sur la ḍamma précédente, ni wāw ni alif prononcés ; le rasm du muṣḥaf demeure tel quel.",
  "L’alif qui suit le wāw du pluriel est séparative, sans madd visé — distinction exercée à l’écriture sur la tablette.",
  "Le reste des lieux recensés de l’addition est fixé au matn.",
 ],
 "pdf-mut23h3a-668": [
  "Le yāʾ s’ajoute en des lieux précis connus par réception des muṣḥaf des grandes villes — recensement et réception, sans analogie.",
  "Motifs le plus souvent allégués : l’inclinaison de lecture dont la graphie épouse la forme, et l’évidence linéaire du mot pour qu’il ne se confonde pas.",
  "Le commentaire expose les lexèmes versifiés avec leurs modes de vocalisation par inclinaison et autres.",
 ],
 "pdf-mut23h3a-669": [
  "Le wāw s’ajoute comme lettre dans des lexèmes recensés de réception connue, sans analogie — pareil au chapitre du yāʾ.",
  "Le nāẓim a compté leurs lieux ; le commentaire expose leur vocalisation et leur conduite à l’arrêt.",
  "L’addition regarde la forme du mot et la face de sa lecture chez les Maghrébins dans la lecture transmise.",
 ],
 "pdf-mut23h3a-670": [
  "Des lexèmes particuliers portent le yāʾ tracé redoublé en ligne selon la réception des premiers muṣḥaf.",
  "Le mot ḏī est écrit disjoint sans exception de ce qui le suit (verset 7 de la sourate 59) ; kay s’écrit avec l’alif tronquée et disjoint dans tout le Coran (même verset).",
  "Danger du chapitre : confondre lié et disjoint — la variation linéaire a été choisie comme rasm à fin de distinction.",
 ],
 "pdf-mut23h3a-671": [
  "Les liés sont le pendant des disjoints : mots formant avec le suivant une unité de sens ou d’usage, que la lettre réunit.",
  "mā jointe au verbe dans l’usage du blâme : au verset 90 de la sourate 2, mā est écrite liée au verbe ; en regard, le mā interrogatif est séparé du verbe (verset 7 de la sourate 59).",
  "Critère : ce dont la prononciation et le sens courent comme un seul mot est lié ; ce où l’interruption sert est disjoint — recensement et réception priment.",
 ],
 "pdf-mut23h3a-672": [
  "Parmi les piliers du chapitre : an et in avec leurs sœurs, et leurs voisines de préposition et de négation — lieux de liaison et d’interruption selon l’emploi.",
  "Le nāẓim a versifié leurs lieux branche par branche.",
  "Deux moteurs du rasm ici : l’abondance d’usage et la crainte de la confusion.",
 ],
 "pdf-mut23h3a-673": [
  "Le syntagme « fils du chemin », cité en composition d’usage, est tracé disjoint dans le muṣḥaf — verset 7 de la sourate 59.",
  "Preuve : la composition idiomatique n’emporte pas la liaison linéaire.",
  "La lettre suit l’arrêt reçu là où il est établi, non l’appréciation du sens.",
 ],
 "pdf-mut23h3a-674": [
  "Ce qui est arrêté lié dans le matn des premiers muṣḥaf s’écrit lié aujourd’hui, sans le disjoindre ; ce qui est arrêté disjoint s’écrit disjoint, sans le lier.",
  "Ce qui n’est pas documenté dans le chapitre recensé relève du canon grammatical général, sans être rattaché au rasm recensé sans rapport des copistes de référence.",
  "Objectif : sécuriser la frontière entre l’arrêté reçu et l’effort personnel.",
 ],
 "pdf-mut23h3a-675": [
  "Achèvement du chapitre : les lieux des liés et des disjoints fixés à la suite, selon l’ordre des lettres ou des outils tel qu’arrêté par le matn.",
  "La dictée et la répétition sur la tablette ont ici leur large part, jusqu’à l’affermissement des formes dans la main de l’élève.",
  "Le critère du sens seul ne préserve pas de l’erreur si le lié et le disjoint sont fondés sur l’appréciation.",
 ],
 "pdf-mut23h3a-676": [
  "Canon maghrébin : le tāʾ féminin est écrit libéré — prononcé t à la liaison et h à l’arrêt.",
  "Témoins vérifiés : le verbe au verset 153 de la sourate 4 ; le nom au milieu du mot — même verset ; le tāʾ nuné au verset 7 de la sourate 17.",
  "La vocalisation des tablettes considère le h comme marque d’arrêt ; ce qui déroge, s’il figure au manuel, est signalé par le matn.",
 ],
 "pdf-mut23h3a-677": [
  "Le savoir est un dépôt transmis aux générations ; le moule rimé en facilite la mémorisation et la fixation du rasm du Coran.",
  "Le nāẓim s’est tenu à ce qui fut convenu ou pratiqué sainement, suivant ses devanciers — notamment l’auteur du Mawrid al-ẓamʾān.",
  "Manières du porteur du Coran : reconnaître la finitude, espérer l’utilité, et l’humilité envers les savants.",
 ],
 "pdf-mut23h3a-678": [
  "Achèvement du poème : dhū al-qaʿda 1229 de l’hégire ; trois cent quatre-vingt-sept bays ; le maître Idrīs al-Wadghīrī al-Bakrāwī.",
  "Excuse adressée au lecteur, sollicitant indulgence et pardon, et exhortation à la supplication pour l’auteur.",
  "Le sceau comme l’ouverture : prière et salut sur le Messager de Dieu, sa famille et ses compagnons.",
 ],
 "pdf-mut23h3a-679": [
  "Fondement du livre : ʿUmdat al-bayān (387 bays, achevée en dhū al-qaʿda 1229) et son commentaire Bahjat al-naẓar (édition et dirāsa Maʿkūl, 2022).",
  "La tradition citée va d’al-Dānī (m. 444) et al-Kharrāz (m. 718) à al-Tanasī (m. 899), avec les anciens traités du ḍabṭ et les poèmes maghrébins tardifs.",
  "La liste officielle du livre ministériel imprimé reste à recopier de l’exemplaire papier.",
 ],
 "pdf-mut23h3a-680": [
  "L’index énumère le mode d’emploi du livre, les compétences de l’année, la répartition périodique et hebdomadaire, puis les vingt-sept leçons, les sources et le présent index.",
  "Les identifiants 652 à 680 correspondent aux entrées du texte arabe, dans l’ordre du manuel.",
  "L’index sert de repérage aux chapitres du rasm et du ḍabṭ pour toute l’année.",
 ],
}

def clean_ar(body):
    """html arabe : fixes, puis [A REMPLACER : ...] → balise arabe honnête."""
    for a, b in FIXES_AR:
        body = body.replace(a, b)
    def _repl(m):
        inner = m.group(1).strip()
        if inner.startswith("نص ") or inner.startswith("حصر ") or inner.startswith("ضبط ") or True:
            pass
        return "[" + inner + BAL_TAG_AR
    body = re.sub(r"\[A REMPLACER\s*[:：]\s*([^\]]+)\]", _repl, body)
    return body

def clean_fr(body):
    """htmlFr : fixes, puis paragraphe « Bays du matn » et balises → mentions honnêtes."""
    for a, b in FIXES_FR:
        body = body.replace(a, b)
    # paragraphe « Bays du matn : [A REMPLACER : X] » → mention de consignation
    body = re.sub(
        r"<p><strong>Bays du matn\s?:</strong>\s*\[A REMPLACER\s*[:：]\s*([^\]]+)\]</p>",
        lambda m: "<p><strong>Bays du matn :</strong> " + m.group(1).strip()
                  + " — à consigner de la source imprimée ; aucun bay restitué de mémoire.</p>",
        body)
    # balises françaises restantes → mention honnête sans la chaîne balise
    body = re.sub(r"\[A REMPLACER\s*[:：]\s*([^\]]+)\]", lambda m: "(à consigner : " + m.group(1).strip() + ")", body)
    # balise nue sans contenu
    body = body.replace("[A REMPLACER]", "(recensement à consigner depuis l’édition 2022)")
    # cas particulier L28 : la liste officielle du livre imprimé
    body = body.replace(
        "la liste officielle telle qu’elle figure dans le livre ministériel imprimé : (à consigner : liste officielle depuis l’exemplaire papier).",
        "la liste officielle telle qu’elle figure dans le livre ministériel imprimé reste à recopier de l’exemplaire papier.")
    return body

def build_lesson(doc, ar_raw, fr_raw, titleAr, titleFr):
    """Assemble html + htmlFr au gabarit de la zone R777."""
    ar = f"<h1>{titleAr}</h1>\n<p>{MARKER_RASM}</p>\n" + clean_ar(ar_raw)
    fr = [f"<h1>{titleFr}</h1>",
          f"<p>{NOTE_RASM}</p>",
          clean_fr(fr_raw),
          f"<p>{RESERVE}</p>",
          "<h2>Ce qu’il faut retenir</h2>",
          "<ol>" + "".join(f"<li>{i}</li>" for i in RETENIR[doc]) + "</ol>"]
    return {"docId": doc, "html": ar, "htmlFr": "\n".join(fr)}

def pose_lessons(slug, lessons):
    """Remplit les slots vides seulement (garde anti-écrasement)."""
    path = f"{REPO}/content/books/{slug}.json"
    d = json.load(io.open(path, encoding="utf-8"))
    by_id = {x.get("docId"): x for x in d["lessons"]}
    done, skipped = [], []
    for l in lessons:
        x = by_id.get(l["docId"])
        if x is None:
            skipped.append((l["docId"], "docId absent du JSON")); continue
        if len(x.get("htmlFr", "") or "") > 200:
            skipped.append((l["docId"], "slot déjà rempli — refus d’écraser")); continue
        x["html"] = l["html"]
        x["htmlFr"] = l["htmlFr"]
        done.append(l["docId"])
    io.open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    print(f"{slug}: {len(done)} pose(s) — {', '.join(done)}")
    for s in skipped:
        print(f"  SKIP {s[0]}: {s[1]}")
    return done, skipped

def part_lessons(doc_ids):
    """Charge la matière parsée et construit les leçons pour les docIds donnés."""
    parsed = json.load(io.open(f"{REPO}/tr-tmp/r808-parsed.json", encoding="utf-8"))
    book = json.load(io.open(f"{REPO}/content/books/rasm-wa-dabt-6ep.json", encoding="utf-8"))
    titles = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in book["lessons"]}
    out = []
    for doc in doc_ids:
        p = parsed[doc]
        ta, tf = titles[doc]
        out.append(build_lesson(doc, p["ar"], p["fr"], ta, tf))
    return out
