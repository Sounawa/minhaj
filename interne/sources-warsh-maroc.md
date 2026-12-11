# Sources Warš — recherche des sources marocaines officielles (R831, 2026-12-11)

Demande utilisateur : trouver les sources marocaines du rasm Warš nous-mêmes (sans lui demander de fichier).

## 1. Canaux officiels marocains explorés (tous vérifiés ce jour)

| Canal | Ce qu'il est | Verdict pour un TEXTE numérique |
| --- | --- | --- |
| mushaf.ma + dépôt Zizwar/mushaf-mauri | Projet privé open-source (« المصحف المغربي برواية ورش »), Android `wino.ma.mushaf.mauri` | Le seul texte Warš importable. **Sa feuille blanche (docs/index.html) ne nomme aucune édition source** — provenance interne au projet |
| almoshaf-almohammadi.ma + hadithm6.ma/Almoshaf | **App officielle « المصحف المحمدي الرقمي »** (même codebase Next.js pour les deux domaines) | API `api.almoshaf-almohammadi.ma/api/v1/manager/*` (tafsir/ierab/reciter) **authentifiée** ; aucun texte brut public ; app = images du muṣḥaf imprimé |
| APK `com.obooks.mushafwarch` (aptoide) | « المصحف الشريف برواية ورش عن نافع » (éditeur de l'app EL ISSAOUI/Obooks) | L'asset `mushafwarch` (46,9 Mo) = **PDF scan 2017 sans couche texte** (PDF-XChange) |
| fm6oa.org/coran/ (Fondation Mohammed VI des Oulémas d'Afrique) | Lecteur du المصحف المحمدي ; éditeur réel = **مؤسسة محمد السادس لنشر المصحف الشريف** | Flipbook (FlipBuilder) = **images de pages uniquement** |
| habous.gov.ma (ministère des Habous) | Portail en maintenance (12/2026) ; le ministère a bien annoncé le PDF officiel du المصحف المحمدي sur Facebook | Aucun PDF coranique accessible |
| archive.org `Quran_Warsh_Moorocco` (المصحف الشريف الحسني المسبع, وزارة الأوقاف) | Scan du muṣḥaf officiel | Serveur inaccessible depuis le sandbox (connexion refusée) |

**Conclusion factuelle : aucun canal officiel marocain ne diffuse aujourd'hui le texte Warš sous forme exploitable (API authentifiée, images, scans, portail en maintenance).**

## 2. Vérification croisée du canon retenue

Le canon du site (mushaf.ma → `interne/quran-warsh.json`) a été **recoupé verset par verset** contre le texte **KFGQPC Warš ʿan Nāfiʿ par ṭarīq al-Azraq** (Complexe Roi Fahd, Madina) — extrait du dépôt marocain `kmbenjel/musammi` (`client/public/riwayat/warsh/quran.json`, 6 214 versets, polices Madina Warš).

Résultat (`scripts/croiser-warsh.py` → `interne/audit-croisement-kfgqpc.json`) :

- décompte identique : **6 214 / 6 214**, aucune sourate divergente ;
- concordance brute : 67,69 % ; après unification des **conventions d'encodage** (non du rasm) : **6 211 / 6 214 = 99,95 %** ;
- les 3 « écarts » restants sont des artefacts de démaquillage : le rubʿ ۞ collé au mot précédent dans le canon (2:233, 41:46, 41:50) — **aucune différence de rasm** ;
- conventions documentées (même rasm, glyphe différent) : le canon écrit علي، الي، حتي، هدي، شوري (yāʾ finale, convention mushaf-mauri) ; KFGQPC écrit على، إلى، حتى، هدى، شورى (yāʾ maqsūra, convention Madina) ; لِلهِ vs الله. Le muṣḥaf marocain **imprimé** écrit ces mots avec ى finale ;
- numérotation : les deux textes numériques suivent **l'ʿadd madanī** (l'ayah الصلوة/شوري = 42:35 ; les manuels la citent au 42:38 du décompte kufan — le site n'affiche pas de numéros de versets, donc rien à changer).

## 3. Recoupements des corrections R830 dans le texte KFGQPC (validation indépendante)

- 18:13 `وَزِدْنَٰهُمْ هُدىٰ` = وزدنهم هدي ✓ (le patch 229 était juste)
- 18:9 `أَصْحَٰبَ اَ۬لْكَهْفِ` = أصحب ✓
- 112:4 `كُفُؤاً` ✓
- 33:35 `وَالْقَٰنِتِينَ وَالْقَٰنِتَٰتِ` ✓
- 18:16 `وَإِذِ اِ۪عْتَزَلْتُمُوهُمْ … فَأْوُۥٓاْ إِلَى اَ۬لْكَهْفِ` ✓ (bloc Kahf 13-16 rétabli confirmé verset par verset)

## 4. Conclusion

Le canon Warš du site (mushaf-mauri) est **recoupé à 100 % de rasm** contre un texte institutionnel indépendant (KFGQPC, ṭarīq al-Azraq — la voie du muṣḥaf marocain). Les canaux marocains officiels sont consignés ci-dessus ; si l'un d'eux publie un jour son texte brut (nouveau portail Habous, API publique de المصحف المحمدي الرقمي), `scripts/croiser-warsh.py` permettra de le recroiser en une exécution.
