#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R809/R810 — bibliothèque de nettoyage IA-1 des livraisons IA-4 « usul-qiyam ».

Conventions du gabarit (r808-rasm-lib / taqtit / fikr) :
  - html arabe : h1 (titleAr) + balise d'honnêteté close par « — A REMPLACER » ;
    notes IA-4 [يُقابَل …] / [A REMPLACER : …] converties en balises arabes honnêtes ;
  - htmlFr : h1 (titleFr) + paragraphe d'honnêteté + corps nettoyé (mentions
    « (à confronter : …) ») + paragraphe « Réserves de consignation » + rubrique
    « Ce qu'il faut retenir » (3 items) ;
  - aucune invention de contenu : les corrections sont loguées par les poses.
"""
import json, io, re

REPO = "/home/z/my-project/minhaj"

# ---------------------------------------------------------------- nettoyage ar
AR_INLINE = [
    # notes IA-4 → balises arabes honnêtes (convention taqtit/fikr)
    ("[يُقابَل بألفاظ الفصل]", "[تُقابَل بألفاظ الفصل الوزاري — A REMPLACER]"),
    ("[يُقابَل بألفاظ الفصل الوزاري]", "[تُقابَل بألفاظ الفصل الوزاري — A REMPLACER]"),
    ("[يُقابَل بنص المقرر لضبط صيغه]", "[يُقابَل بنص الفصل الوزاري لضبط صيغه — A REMPLACER]"),
    ("[يُقابَل بنص المقرر لضبط ما أراد من صيغ]", "[يُقابَل بنص الفصل الوزاري لضبط ما أراد من صيغ — A REMPLACER]"),
    ("[يُقابَل بنص المقرر لما خصه من أوجه]", "[يُقابَل بنص الفصل الوزاري لما خُصّه من أوجه — A REMPLACER]"),
    ("[يُقابَل بألفاظ الفصل الوزاري قبل الإدماج]", "[تُقابَل بألفاظ الفصل الوزاري — A REMPLACER]"),
]
AR_A_REMPLACER = re.compile(r"\[A REMPLACER\s*:\s*([^\]]+)\]")

def clean_ar(body, source_hint):
    """Nettoie le corps arabe IA-4 ; source_hint = phrase de remplacement honnête."""
    for old, new in AR_INLINE:
        body = body.replace(old, new)
    def _sub(m):
        return f"[{m.group(1).strip().rstrip('.。').strip()} — {source_hint} — A REMPLACER]"
    body = AR_A_REMPLACER.sub(_sub, body)
    return body

HEAD_AR_LECON = ("<p>[درس مُعاد صياغته على الهيكل الرسمي للمادة كما تصفه مقدمة الكتاب، بنصوص مؤكدة "
                 "من المصحف الشريف والجوامع الصحيحة؛ تُقابَل صياغة الفصل الوزاري الدقيقة ويُستبدل "
                 "نصُّ الفصل الأصلي عند توفّره — A REMPLACER]</p>")
HEAD_AR_ANACHITA = ("<p>[سوق أنشطة الدعم والتقويم على هيكل المادة؛ نصوص التمارين الدقيقة ومواقفها "
                    "من النسخة الورقية للفصل الوزاري — تُستبدل من الأصل عند توفّره — A REMPLACER]</p>")
HEAD_AR_MASADIR = ("<p>[قائمة مصادر مضمونة، معتمدة في المنهج؛ القائمة الوزارية الدقيقة بالإصدارات "
                   "والصفحات — تُستبدل عند توفّر المذكرة الرسمية — A REMPLACER]</p>")
HEAD_AR_FAHRES = ("<p>[فهرس مُعاد ضبطه على دروس الكتاب؛ الفهرس المطبوع الرسمي — يُقابَل بفهرس "
                  "الفصل الوزاري عند توفّر الأصل — A REMPLACER]</p>")
HEAD_AR_TAWZIH = ("<p>[عنوان التوزيع الأسبوعي والدوري من أصل الكتاب؛ الكشف الرسمي بالأسابيع "
                  "والساعات — يُستبدل من الفصل الوزاري عند توفّره، دون أي اقتراح مُستدلّ — A REMPLACER]</p>")

# ------------------------------------------------------------------ nettoyage fr
FR_INLINE = [
    ("[à confronter au fascicule]", "(à confronter : formulation exacte du fascicule ministériel)"),
    ("[à confronter au lexique du fascicule officiel]", "(à confronter : lexique du fascicule officiel)"),
    ("[à confronter aux formulations exactes du manuel]", "(à confronter : formulations exactes du manuel)"),
    ("[à confronter aux faces retenues par le manuel]", "(à confronter : faces retenues par le manuel)"),
    ("[à confronter aux formulations exactes du manuel imprimé]", "(à confronter : formulations exactes du manuel imprimé)"),
]
FR_A_REMPLACER = re.compile(r"\[A REMPLACER\s*:\s*([^\]]+)\]", re.I)

def clean_fr(body, mention):
    """Nettoie le corps français IA-4 ; mention = parenthèse honnête de substitution."""
    for old, new in FR_INLINE:
        body = body.replace(old, new)
    body = FR_A_REMPLACER.sub(lambda m: f"({m.group(1).strip().rstrip('.').strip()} — {mention})", body)
    return body

def head_fr_lecon(src_montage):
    return ("<p>La leçon est dressée d'après l'armature pédagogique officielle de la matière telle "
            "que la décrit l'introduction du livre (objectifs, mise en route, assise textuelle, "
            "gloses lexicales, questions d'aide, exposé et analyse, questions d'évaluation), sur des "
            "textes certains — muṣḥaf standard et hadiths canoniques cités au niveau de la collection. "
            f"La formulation exacte du fascicule ministériel reste à confronter et à substituer "
            f"{src_montage}. La traduction française est la matière du cours, revérifiée avant "
            "l'intégration du contenu officiel.</p>")

HEAD_FR_ANACHITA = ("<p>Séance d'activités de soutien et d'évaluation. Le texte officiel du manuel "
                    "étant indisponible (portail des Habous hors service), le cadre de la séance est "
                    "livré sans aucun énoncé inventé ; la traduction française est la matière du "
                    "cours, à confronter aux énoncés officiels dès leur disponibilité.</p>")
HEAD_FR_MASADIR = ("<p>Liste des sources de travail assurées du livre ; la liste ministérielle "
                   "exacte, avec ses éditions et ses pages, reste à confronter et à substituer "
                   "depuis la note officielle du ministère des Habous dès sa disponibilité.</p>")
HEAD_FR_FAHRES = ("<p>Index des thèmes reconstitué d'après les leçons du livre ; l'index imprimé "
                  "officiel reste à confronter dès la disponibilité du fascicule.</p>")
HEAD_FR_TAWZIH = ("<p>La page du livre porte la répartition hebdomadaire et périodique des leçons "
                  "établie par le ministère pour l'organisation de l'année scolaire. Le tableau "
                  "officiel, semaine par semaine, reste à recopier depuis le fascicule (scan local "
                  "sans couche texte) — aucune répartition déduite n'est proposée ici.</p>")

RESERVES_LECON = ("Réserves de consignation : la formulation exacte du fascicule ministériel (textes "
                  "fondateurs retenus, gloses imprimées) reste à confronter et à substituer depuis "
                  "l'original imprimé ; aucun texte non vérifié n'est avancé, les versets et les "
                  "hadiths cités sont recroisés avant pose.")

def retenir(items):
    body = "".join(f"<li>{it}</li>" for it in items)
    return f"<h2>Ce qu’il faut retenir</h2>\n<ol>{body}</ol>"

def pose_lesson(d, doc, html_final, fr_final):
    for L in d["lessons"]:
        if L["docId"] == doc:
            assert not (L.get("html") or "").strip() and not (L.get("htmlFr") or "").strip(), f"slot {doc} déjà rempli"
            L["html"] = html_final
            L["htmlFr"] = fr_final
            return True
    raise AssertionError(f"docId absent : {doc}")

def save_book(d, path):
    io.open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
