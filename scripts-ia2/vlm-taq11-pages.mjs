// Z2-75 — taqtit-tanawi-2 leçon 11 (pdf-mut23h30-510, استخراج بعد القطر ونصف الفضلة) — lectures VLM pages 98-106
// Méthode IA-2 consolidée : transcriptions pleine-page 200 dpi, adjudication finale par lecture directe de l'agent.
import ZAI from '/home/z/node_modules/z-ai-web-dev-sdk/dist/index.js';
import fs from 'fs';

const DIR = '/home/z/my-project/pdf-work/t11';
const pages = ['098','099','100','101','102','103','104','105','106'];

const ask = (p) => `Page ${p} d'un manuel scolaire marocain d'astronomie traditionnelle (التوقيت — science du calcul des horaires), arabe, sens de lecture droite→gauche, 2ᵉ année du cycle secondaire traditionnel. Livre officiel « عمدة أهل الثبت في التوقيت » (math al-ʿUmda), ministère des Habous. Il s'agit de la leçon 11 « استخراج بعد القطر ونصف الفضلة » (extraction de la distance du diamètre [orthogonal] et de la demi-différence).

Transcris la page ENTIÈRE en arabe, fidèlement, mot à mot :
- Respecte la structure : titres de rubriques (أهداف الدرس، التهييد، المتن، شرح، استخلاص المضامين، التحليل، القاعدة، مثال تطبيقي، التقويم، الاستثمار، أقرأ النص، الإعداد القبلي …), paragraphes, listes numérotées, encadrés, tableaux.
- Numérote les rubriques avec [TITRE] … [/TITRE].
- Numérote les encadrés/formules avec [CADRE] … [/CADRE].
- Les tableaux : rends-les ligne par ligne avec | séparateurs.
- Les nombres imprimés en chiffres arabes-orientaux (٠١٢٣٤٥٦٧٨٩) : transcris-les tels quels.
- Les références en rouge de la marge [كتاب … ص: …] : transcris-les intégralement.
- Ne saute AUCUNE phrase. Un mot illisible : écris [؟]. Ne devine pas au-delà de ce qui est imprimé.
- Garde la vocalisation diacritique telle qu'imprimée.

Réponds UNIQUEMENT avec la transcription structurée, sans commentaire.`;

async function main() {
  const zai = await ZAI.create();
  const out = [];
  for (const pg of pages) {
    const img = `${DIR}/p-${pg}.jpg`;
    const b64 = fs.readFileSync(img).toString('base64');
    try {
      const res = await zai.createChatCompletionVision({
        messages: [{ role: 'user', content: [
          { type: 'text', text: ask(pg) },
          { type: 'image_url', image_url: { url: `data:image/jpeg;base64,${b64}` } },
        ]}],
        model: 'glm-5v-turbo', max_tokens: 4000,
      });
      const txt = res.choices[0].message.content;
      out.push(`\n\n========== PAGE ${pg} ==========\n` + txt);
      console.log(`PAGE ${pg} OK (${txt.length} car)`);
      fs.writeFileSync(`${DIR}/reads.md`, out.join(''));
    } catch (e) {
      console.log(`PAGE ${pg} FAIL: ${e.message}`);
      out.push(`\n\n========== PAGE ${pg} = FAIL: ${e.message} ==========\n`);
      fs.writeFileSync(`${DIR}/reads.md`, out.join(''));
    }
  }
  fs.writeFileSync(`${DIR}/reads.md`, out.join(''));
  console.log('Écrit:', `${DIR}/reads.md`);
}
main().catch(e => { console.error('VLM_FAIL', e.message); process.exit(1); });
