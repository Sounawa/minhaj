#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R817 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "7c41d9e8a2f64b30c5d8e1a096b74235"
ENTRY = """## R817 — 2026-12-10 — IA-1 — usul-fiqh-tanawi-1 : leçons 4-7 livrées (QA PASS ×4, registre hand → 1580) ; scans locaux restaurés du vestige /tmp ; cap savant 1909/1909

- REÇU du propriétaire : « continue » → exécution du SUIVANT de R815 : deuxième fournée du livre usul-fiqh-tanawi-1.
- SYNC : 32774a4. NUMÉROTATION : le numéro R816 a été pris par l’autre agent (c542233, confrontation VLM usul-qiyam-5ep suite R813, renuméroté après collision avec 85935df) → le présent round est R817.
- SCANS : content/textbooks-src/ PERDU au recycle du bac à sable (hors suivi git, convention .gitignore R812) — collection retrouvée dans le vestige /tmp/my-project/content/textbooks-src (43 scans, 671 Mo) et recopiée au dépôt ; usul-fiqh-1-thanawi_text.pdf revérifié (200 p., ص 198 imprimé sur PDF 198 → offset 0 confirmé). Résilience : la source archive.org (item 1_20220304_20220304_2251) est actuellement sous 429 persistant — le vestige /tmp a suffi ; à refaire si double recycle.
- LEÇONS 4-7 LIVRÉES (gabarit du livre sœur usul-fiqh-tanawi-2 inchangé) :
  - 3d-4 « Les termes de la discipline : la science, la croyance, le doute, l’opinion » (pp.29-34, 4 279 car) : les termes clés des sciences ; العلم = الجزم المطابق للحق (Ibn Ǧuzayy, Taqrīb p.141) ; الاعتقاد = تيقن المعتقد من غير علم (al-Bāǧī, Ḥudūd p.97) + الاعتقاد الفاسد (ex. قدم العالم) ; الشك = تجويز أمرين (p.98) ; الظن (الطرف الراجح) ; الوهم ; المقبول = خبر الثقة (p.144 — خبر الآحاد) ; الموافقة = المتواتر (al-Raǧraǧī, Rafʿ al-Niqāb 5/30) ; المشهور (Šarḥ al-Maḥallī ʿalā l-Ǧawāmiʿ 1/171 + réserve : pas de consensus chez les uṣūlīs) ; الاستثمار al-Bāqillānī (الدال/المدلول/المستدل).
  - 3d-5 « La preuve et ses catégories » (pp.35-41, 4 565 car) : règle de méthode (ne pas égaliser les rangs) ; dalīl ʿaqlī ḍarūrī/naẓarī (Taqrīb p.143 ; ex. le double > l’un / le monde advenu, seuil de la zakāt) ; dalīl ḥissī + les voies ḥads/tarība/tuwātur (ex. du feu, Bagdad-la Mecque) — du doute à l’opinion puis la science ; dalīl naqlī 3 sortes catégoriques (Coran, Sunna massive, consensus explicite) — l’économie du poème justifiée ; qiyās manṭiqī : istithnāʾ/ʾiqtirān (ex. le nabiḏ), burhān vs ẓann ; الاستثمار al-Raǧraǧī (Rafʿ al-Niqāb 1/623 : المتواترات/المجربات/الحدسيات) ; bays du متن lus p.35.
  - 3d-6 « L’induction et l’analogie exemplaire ; le beau et le laid » (pp.42-47, 4 893 car) : istiqrāʾ nāqiṣ (ex. crocodile — ne donne que l’opinion) / tāmm (كل إنسان يموت) ; l’exemple grammatical du poème (الرفع) ; qiyās fiqhī/tamthīl (Taqrīb p.148 ; nabiḏ/khamr — origine de l’avis et source du fiqh) ; rapport rationnel/transmis (al-Muwāfaqāt 1/125 — al-Šāṭibī) ; taḥsīn/taqbīḥ : Sunna (par la Loi) vs Muʿtazila (par l’intellect avant la Loi, principe premier + branches) + terrain d’accord ; الاستثمار al-Raǧraǧī (المنقذ الغريق — deux aspects) ; متن bays lus visuellement pp.42-43 (crop 170 dpi empilé).
  - 3d-7 « Le statut des choses avant la Loi ; l’imposition des sens, l’usage, le rapport » (pp.48-53, 5 212 car) : أقوال ثلاثة — الإباحة (Abū l-Faraǧ al-Asfahānī + plus des ḥanafītes/shāfiʿites), التحريم (Abū Bakr al-Abharī al-Mālikī + Muʿtazila, dalīl البقرة 28), التوقف — choix du Nāẓim (suivant al-Ašʿarī, al-Ġazālī, Ibn al-Ḥāǧib ; deux sens : al-Ġazālī/al-Āmidī — pas de statut dans l’instant — vs al-Bayḍāwī — statut inconnu en soi) ; le poème déclare corrompu tout dire sans indication légale ; šukr al-munʿim (par la Loi pour la Sunna — dalīl al-Isrāʾ 15 — vs par l’intellect pour les Muʿtazila ; « même question que le taḥsīn » selon les vérificateurs) ; waḍʿ (Taqrīb p.155 + متن « أن يُجعل للمعنى عَلَمٌ لفظٌ يفيد ما لدى النفس ارتسمًا », ex. الإنسان) ; أقسام : أولي/المرتجل, الشرعي (الصلاة), العرفي الخاص (العرض والجوهر), العرفي العام (الدابة) ; istiʿmāl ; ḥaml (qualité de l’auditeur, droit/erroné) ; ordre de l’être : waḍʿ → istiʿmāl → ḥaml ; al-Qarāfī (3 sens du waḍʿ) ; متن bays lus visuellement p.48 (le titre rouge فصلٌ في إتباع الوضع confirmé).
- QA : qa-lesson.py PASS ×4 (0 arabe dans le htmlFr, guillemets appariés, balises appariées, 0 apostrophe droite, auto-fix NNBSP) ; build-site vert : leçons 1 887 (1 846 transcrites), savant 1 909/1 909 — 0 en attente du cap, garde-h1 0/2 ; navigateur : /livres/usul-fiqh-tanawi-1/pdf-mut23h3d-7.html — h1 ✓, 4 h2 ✓, 5 items ✓, 0 débordement.
- REGISTRE : hand → 1 580 (+4 : pdf-mut23h3d-4..7) ; miroir racine resynchronisé.
- MATRICE (scripts/r817-usul1-matrice.py) : leçons 4-7 → prete (7/27 ; 20 afaire).
- AVANCEMENT : leçons 1 842 → 1 846 transcrites ; usul-fiqh-tanawi-1 : 7/27 ; books complets inchangés.
- SUIVANT : leçons 8→27 du livre (fournées de 3-4 par round, متن en lecture visuelle) ; passe éditoriale guillemets (30 docs) ; refonte translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep aux scans ; ré-acquisition du scan taqtit-2 (ISBN 978-9920-770-96-5) ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R817" in content:
    print("REFUS : entrée R817 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R817 ajoutée, trace", TRACE)
