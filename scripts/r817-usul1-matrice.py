#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R817 — matrice : leçons 4-7 d'usul-fiqh-tanawi-1 passées en prete."""
import io

PATH = '/home/z/my-project/minhaj/scripts-translate/MATRICE-SOURCES.md'
NOTE = {
    4: 'livrée R817 (htmlFr 4 279 car, qa-lesson PASS) ; termes : ʿilm (Ibn Ǧuzayy, Taqrīb p.141), iʿtiqād (al-Bāǧī, Ḥudūd p.97), šakk (p.98), ẓann, wahm, maqbūl (p.144), muwāfaqa/mutawātir (al-Raǧraǧī, Rafʿ al-Niqāb 5/30), mashhūr (Šarḥ al-Maḥallī 1/171) ; استثمار al-Bāqillānī',
    5: 'livrée R817 (htmlFr 4 565 car, qa-lesson PASS) ; dalīl ʿaqlī ḍarūrī/naẓarī (Taqrīb p.143), ḥiss + ḥads/tarība/tuwātur (ex. feu, Bagdad-Mecque), naql 3 sortes catégoriques, qiyās manṭiqī istithnāʾ/ʾiqtirān + burhān/ẓann ; الاستثمار al-Raǧraǧī (Rafʿ al-Niqāb 1/623) ; bays متن lus p.35 (التواتر/النقل/القياس)',
    6: 'livrée R817 (htmlFr 4 893 car, qa-lesson PASS) ; istiqrāʾ nāqiṣ/tāmm (ex. crocodile, كل إنسان يموت), qiyās fiqhī/tamthīl (Taqrīb p.148, nabiḏ/khamr), rapport rationnel/transmis (al-Muwāfaqāt 1/125), taḥsīn/taqbīḥ Sunna vs Muʿtazila ; متن bays lus visuellement pp.42-43 (170 dpi empilé) ; الاستثمار al-Raǧraǧī (المنقذ الغريق)',
    7: 'livrée R817 (htmlFr 5 212 car, qa-lesson PASS) ; أقوال ثلاثة : ibāḥa (al-Asfahānī + ḥanafītes/shāfiʿites), taḥrīm (al-Abharī al-Mālikī + Muʿtazila, البقرة 28), tawaqquf — choix du Nāẓim (al-Ašʿarī, al-Ġazālī, Ibn al-Ḥāǧib ; 2 sens : al-Ġazālī/al-Āmidī vs al-Bayḍāwī) ; šukr al-munʿim (Isrāʾ 15) ; waḍʿ/istiʿmāl/ḥaml (Taqrīb p.155, ex. الإنسان/الصلاة/العرض والجوهر/الدابة ; al-Qarāfī 3 sens du waḍʿ) ; متن bays lus visuellement p.48 + فصلٌ في إتباع الوضع (titre rouge du livre)',
}
content = io.open(PATH, encoding='utf-8').read()
lines = content.split('\n')
done = 0
for i, ln in enumerate(lines):
    if ln.startswith('| usul-fiqh-tanawi-1 | '):
        try:
            n = int(ln.split(' | ')[2].split('-')[-1])
        except (IndexError, ValueError):
            continue
        if n in NOTE and ' | afaire | ' in ln:
            parts = ln.split(' | ')
            parts[4] = 'prete'
            parts[6] = NOTE[n]
            lines[i] = ' | '.join(parts)
            done += 1
if done != 4:
    raise SystemExit(f'REFUS : {done}/4 lignes modifiées — état inattendu, rien écrit.')
io.open(PATH, 'w', encoding='utf-8').write('\n'.join(lines))
print(f'✓ matrice : 4 lignes (leçons 4-7) passées en prete')
