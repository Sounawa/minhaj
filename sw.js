/* Service worker du Minhaj — cache intelligent, aucune dépendance.
 *
 * Stratégie :
 *   - précache léger à l'installation : accueil, feuille de style, moteur de
 *     recherche, manifeste, icônes (jamais le hors-ligne mono-fichier de
 *     31 Mo, ni les 2016 pages — celles-ci se mettent en cache à la visite) ;
 *   - pages HTML : réseau d'abord (fraîcheur à chaque visite en ligne ; le
 *     site est régénéré à chaque poussée), repli sur le cache hors connexion ;
 *   - feuille de style, moteur de recherche, manifeste : réseau d'abord
 *     (chaque déploiement est visible dès la première visite en ligne),
 *     repli sur le cache hors connexion ;
 *   - icônes : périmé-puis-revalide (servi du cache, rafraîchi en fond) ;
 *   - polices Google (cross-origin, opaques) : cache d'abord (stables).
 * Le nom de cache est versionné : une nouvelle version du sw.js purge les
 * anciennes entrées à l'activation.
 */
const CACHE = 'minhaj-v10';
const PRECACHE = [
  './',
  'assets/style.css',
  'recherche.js',
  'manifest.webmanifest',
  'icone-192.png',
  'icone-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE)
      .then((c) => c.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((cles) => Promise.all(cles.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const requete = event.request;
  if (requete.method !== 'GET') return;
  const url = new URL(requete.url);

  /* polices Google : cache d'abord (réponses opaques, stables) */
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    event.respondWith(
      caches.open(CACHE).then((c) => c.match(requete).then((r) => r || fetch(requete).then((rep) => {
        c.put(requete, rep.clone());
        return rep;
      })))
    );
    return;
  }

  if (url.origin !== location.origin) return;

  /* pages HTML : réseau d'abord, cache en repli hors connexion */
  if (requete.mode === 'navigate' || (requete.headers.get('accept') || '').includes('text/html')) {
    event.respondWith(
      fetch(requete).then((rep) => {
        const copie = rep.clone();
        caches.open(CACHE).then((c) => c.put(requete, copie));
        return rep;
      }).catch(() =>
        caches.match(requete).then((r) => r || caches.match('./'))
      )
    );
    return;
  }

  /* feuille de style, scripts et manifeste : réseau d'abord (fraîcheur
     immédiate à chaque déploiement), cache en repli hors connexion */
  const chemin = url.pathname.replace(/^[^]*/, '');
  const critique = /\.(css|js|webmanifest)$/.test(url.pathname) ||
                   url.pathname.endsWith('/manifest.webmanifest');
  if (critique) {
    event.respondWith(
      fetch(requete).then((rep) => {
        if (rep.ok) {
          const copie = rep.clone();
          caches.open(CACHE).then((c) => c.put(requete, copie));
        }
        return rep;
      }).catch(() =>
        caches.match(requete).then((r) => r || Response.error())
      )
    );
    return;
  }

  /* autres ressources locales (icônes…) : périmé-puis-revalide */
  event.respondWith(
    caches.open(CACHE).then((c) => c.match(requete).then((r) => {
      const reseau = fetch(requete).then((rep) => {
        if (rep.ok) c.put(requete, rep.clone());
        return rep;
      }).catch(() => r);
      return r || reseau;
    }))
  );
});
