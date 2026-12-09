#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R801 — poses tajwid-3es partie 3 (455-458, باب ترقيق الراءات), nettoyage de la livraison IA-4 part. 3/6.
Bays plausibles consignés avec balises honnêtes ; bays garbage de l'OCR consignés en réserve
(non restitués) ; htmlFr IA-4 instables (« l'empire », « obturateur arch », « pores », « window »...)
réécrits proprement sur la base des bays cités, sans doctrine ajoutée hors le md."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, MARKER, NOTE_TAJW

d = json.load(io.open("/home/z/my-project/minhaj/content/books/tajwid-3es.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in d["lessons"]}


def lesson(docId, sujet, num, arabe, secs, retenir, reserve=""):
    titleAr, titleFr = TITLES[docId]
    fr = [f"<h1>{titleFr}</h1>",
          f"<p>{num} du manuel de tajwīr de la troisième année du cycle secondaire, sur le poème <em>ad-Durar al-lawāmiʿ</em>. "
          f"{NOTE_TAJW} {sujet}</p>"]
    for h, p in secs:
        fr.append(f"<h2>{h}</h2>")
        fr.append(f"<p>{p}</p>")
    if reserve:
        fr.append(f"<p>Réserves de consignation : {reserve}</p>")
    fr.append("<h2>Ce qu'il faut retenir</h2>")
    fr.append("<ol>" + "".join(f"<li>{i}</li>" for i in retenir) + "</ol>")
    html = f"<h1>{titleAr}</h1>\n<p>{MARKER}</p>\n{arabe}"
    return {"docId": docId, "html": html, "htmlFr": "\n".join(fr)}


def bq(rows, bal=True):
    """rows: liste (texte, balise OCR ou None)."""
    out = "<blockquote>" + "".join(
        f"<p>{t}" + (f" <span style=\"color:gray\">[{b}]</span>" if b else "") + "</p>"
        for t, b in rows) + "</blockquote>"
    return out


L = []
# L09 — 455 : rāʾ ouverte mince · après kasra lāzima
L.append(lesson("pdf-mut23h2z-455",
    "Elle ouvre le chapitre de l'atténuation des rāʾ : le rāʾ ouvert est mince, et le rāʾ après une kasra durable.",
    "Leçon 9",
    "نص النظم (خاتمة المطلب الأول — lecture conservatrice) :\n" + bq([
        ("رَقِّقْ وَرْشُ فَتْحَ كُلِّ رَاءْ", None),
        ("خَوْ خَبِيرًا وَبَصِيرًا وَالْبَصِيرْ", "قراءة OCR غير مؤكدة"),
        ("وَالسَّيْرَ وَالطَّيْرَ وَفِي حَيْرًا", "قراءة OCR غير مؤكدة"),
        ("وَبَعْدَ كَسْرٍ لَازِمٍ كَنَاظِرَةْ", None),
        ("إِلَّا إِذَا سَكَنَ ذُو اسْتِعْلَاءْ", None),
        ("فَإِنَّهَا قَدْ فُخِّمَتْ كَمِصْرًا", "قراءة OCR غير مؤكدة"),
        ("وَفُخِّمَتْ فِي الْأَعْجَمِيِّ وَإِرَمْ", "قراءة OCR غير مؤكدة")]),
    [("La règle-maîtresse : le rāʾ ouvert est mince",
      "Entrée du chapitre de l'atténuation des rāʾ : chez Warš, tout rāʾ ouvert (fatḥ) se lit mince (tarqīq). Le poème aligne aussitôt le dictionnaire des cas nominés qui font le sel du chapitre — khābīr, baṣīr, al-baṣīr, as-sayr, aṭ-ṭayr et le dossier de Ḥayrāʾ — dont les seconds hémistiches restent balisés en lecture conservatrice."),
     ("Après une kasra durable (lāzima)",
      "Le rāʾ qui suit une kasra durable (lāzima), comme dans nāẓira, se lit mince — sauf si une lettre d'exaltation (mustaʿlā : ṣād, ḍād, ṭāʾ, ẓāʾ, ġayn, qāf, khāʾ) quiescente s'interpose, auquel cas le rāʾ se lit épais. Les cas nominés du poème : Miṣr, l'ethnonyme désignant l'étranger (al-ʿajamī) et Iram — tous lus au tafkhīm. Doctrine consignée depuis les bays du poème ; les exceptions exactes et le détail des cas se vérifient au commentaire (~pp. 106-108), recroisement restant à faire.")],
    ["Tout rāʾ ouvert se lit mince chez Warš.",
     "Après kasra durable : tarqīq — sauf sākin mustaʿlā interposé : tafkhīm (Miṣr, al-ʿajamī, Iram).",
     "Le dictionnaire nominé du chapitre (khābīr, baṣīr, sayr, ṭayr, Ḥayrāʾ) reste balisé : recroisement au commentaire."],
    "les seconds hémistiches des bays des cas nominés (khābīr, baṣīr, al-baṣīr, sayr, ṭayr, Ḥayrāʾ) ne sont pas restitués à l'OCR — consignés non restitués, à lever au commentaire an-Nujūm aṭ-Ṭawāliʿ pp. 106-108."))
# L10 — 456 : le sākin mustaʿlā prime sur la kasra
L.append(lesson("pdf-mut23h2z-456",
    "Elle traite le pouvoir de la lettre d'exaltation quiescente, qui fait exception au tarqīq après kasra.",
    "Leçon 10",
    "نص النظم (الساكن المستعلي — lecture conservatrice) :\n" + bq([
        ("إِلَّا إِذَا سَكَنَ ذُو اسْتِعْلَاءْ", None),
        ("فَإِنَّهَا قَدْ فُخِّمَتْ", "reprise confirmée"),
        ("وَقَبْلَ مُسْتَعِلٍ عَلَى كُلِّ خَالِفْ", "قراءة OCR غير مؤكدة"),
        ("وَإِنْ حَالَ الْأَلِفْ", "قراءة OCR غير مؤكدة")]),
    [("La règle : l'exaltation quiescente prime",
      "Le complément de la leçon précédente : quand un rāʾ mince candidat est suivi ou précédé d'une lettre d'exaltation quiescente (sākin mustaʿlā), l'exaltation prime — le rāʾ se lit épais. C'est le cas de Miṣr donné au bay précédent : la qāf quiescente qui suit la kasra retourne le rāʾ au tafkhīm."),
     ("La contiguïté et le cas de l'alif séparateur",
      "Le poème précise la portée du critère : un alif séparateur ne brise pas la contiguïté — le dossier du rāʾ suivi d'un alif isolé avant le mustaʿlā entre dans la règle selon le bay balisé (« wa-in ḥāla l-alif »). Les hémistiches exacts de ce volet restent fragiles à l'OCR et la doctrine générale (épaississement avant ou après mustaʿlā quiescent, contiguïté brisée ou non) se vérifie au commentaire — la consignation porte la règle avec réserve.")],
    ["Sākin mustaʿlā (avant ou après) : le rāʾ après kasra se lit épais — l'exaltation prime.",
     "Un alif séparateur ne brise pas la contiguïté (dossier balisé, à recroiser).",
     "Les hémistiches exacts de ce volet restent balisés OCR."],
    "deux bays du md IA-4 restent non restitués à l'OCR (« إِذْ عَلَبَّ... », segment « بَلْ صَافِرَتْ... ») — consignés non restitués ; les hémistiches retenus ci-dessus (wa-qabla mustaʿlin, wa-in ḥāla l-alif) sont balisés et se recroisent au commentaire pp. ~108-110."))
# L11 — 457 : rāʾ quiescente en fin de mot · le dossier de Bishr
L.append(lesson("pdf-mut23h2z-457",
    "Elle traite le rāʾ quiescent en fin de mot — tous les lecteurs le mincissent après kasra — et la rencontre de l'exaltation.",
    "Leçon 11",
    "نص النظم (الراء الساكنة — lecture conservatrice) :\n" + bq([
        ("وَكُلُّهُمْ رَقَّقَهَا إِنْ سَكَنَتْ", None),
        ("إِلَّا إِذَا لَقِيَتْ مُسْتَعْلِيًّا", None),
        ("فَغَلِّظَنْ وَاتْرُكْ سَبِيلَ الْخِلَافْ", "قراءة OCR غير مؤكدة"),
        ("وَرَقَّقَ الْأُولَى لَهُ مِنْ بِشْرْ", "قراءة OCR غير مؤكدة")]),
    [("Le rāʾ quiescent en fin de mot",
      "Tous les lecteurs s'accordent : le rāʾ quiescent en fin de mot, précédé de kasra, se lit mince — la légèreté de la finale s'impose. La règle se ferme dès qu'un mustaʿlā interne au mot apparaît : épaississement, sans divergence entre les transmetteurs — le poème invite à laisser là le chemin de la divergence."),
     ("Le dossier de Bishr",
      "Le poème cite le mot nominé de ce volet (bīshr, site balisé) : le premier rāʾ y entre dans la règle du tarqīq selon la lecture conservatrice consignée ; le libellé exact de l'hémistiche et le rang du rāʾ visé (premier ou second selon le dossier) se recroisent au commentaire (~pp. 110-111). Doctrine pratique de la leçon : en fin de mot, la kasra commande la minceur ; l'exaltation interne commande l'épaisseur — l'élève lit les deux règles tour à tour.")],
    ["Le rāʾ quiescent en fin de mot après kasra : tous les lecteurs le mincissent.",
     "Rencontre d'un mustaʿlā interne : épaississement, sans divergence entre les transmetteurs.",
     "Le dossier de Bīshr reste balisé : hémistiche et rang du rāʾ à recroiser."],
    "hémistiche « فَتَحُ لِخَفَّةِ... » du md IA-4 non restitué à l'OCR ; le site bīshr (بشر/بشرر — le titre du livre écrit بشرر) reste à trancher au commentaire pp. 110-111."))
# L12 — 458 : rāʾ kasré · accord sur Bishr · arrêt sur le rāʾ
L.append(lesson("pdf-mut23h2z-458",
    "Elle clôt le chapitre : le rāʾ suivi d'une kasra ou d'un yāʾ passager, l'accord sur le cas de Bishr, et l'arrêt sur le rāʾ.",
    "Leçon 12",
    "نص النظم (الألسنة المتشعبة وخاتمة الباب — lecture conservatrice) :\n" + bq([
        ("وَقَبْلَ كَسِرَةٍ وَيَاءٍ فَخِّمَا", None),
        ("إِذْ لَا اعْتِبَارَ لِتَأَخُّرِ السَّبَبْ", "قراءة OCR غير مؤكدة"),
        ("وَإِغْفَالُ اعْتُبِرَ فِي بِشْرْ", None),
        ("وَالِاتِّفَاقُ أَنَّهَا مَكْسُورَةْ", None),
        ("لَكِنَّهَا فِي الْوَقْفِ بَعْدِ", None),
        ("مَحْصُورَةٌ وَالْمَآلُّ مِثْلُ الزَّرْ", "fin غير مؤكدة")]),
    [("Le rāʾ suivi d'une kasra ou d'un yāʾ passager",
      "Le poème traite les fines bifurcations du chapitre : le rāʾ précédé d'une kasra passagère (ʿāriḍa) ou suivi d'un yāʾ ne s'épaissit pas par simple retard de cause — le critère du retard de la cause reste balisé [segment OCR]. Le cas de Bishr y est frappé du sceau de l'accord : sa kasra est avérée, tous les transmetteurs la reconnaissent."),
     ("L'arrêt sur le rāʾ",
      "Clôture du chapitre : à l'arrêt, la règle se referme sur une exécution bornée (maḥṣūra) que le poème compare au dossier de az-Zar — le libellé exact de la fin du bay reste non restitué à l'OCR. Doctrine d'école consignée depuis le poème : après les règles du chapitre, l'élève garde la ligne maîtresse — la kasra mincit, l'exaltation épaissit, l'arrêt juge — et le dictionnaire nominatif (khābīr, baṣīr, Miṣr, Bīshr...) est la seule clé contre les cas bâtards.")],
    ["Kasra passagère ou yāʾ : pas d'épaississement par simple retard de cause (critère balisé).",
     "Accord des transmetteurs sur le cas de Bishr : kasra avérée.",
     "À l'arrêt sur le rāʾ : exécution bornée, comparée au dossier de az-Zar — fin de bay à recroiser."],
    "fin du bay de l'arrêt (« وَالْمَآلُّ مِثْلُ الزَّرْ... ») non restituée à l'OCR ; le segment du retard de cause balisé ; recroisement au commentaire pp. ~111-112 indispensable pour ces deux points."))

pose_lessons("tajwid-3es", L)
