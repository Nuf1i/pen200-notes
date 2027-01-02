/* Offline cache for single-page pen200-notes (hash routing: #m16, #m17, …) */
var CACHE_VERSION = '16';
var CACHE_NAME = 'pen200-notes-' + CACHE_VERSION;

function scopeUrl(path) {
  return new URL(path, self.registration.scope).href;
}

function isAppShellRequest(request) {
  if (request.mode === 'navigate') return true;
  var url = new URL(request.url);
  if (url.origin !== self.location.origin) return false;
  var path = url.pathname;
  var last = path.split('/').pop() || '';
  if (!last || last === 'index.html') return true;
  return !/\.[a-z0-9]+$/i.test(last);
}

function putInCache(request, response) {
  if (!response || response.status !== 200) return;
  var copy = response.clone();
  caches.open(CACHE_NAME).then(function (cache) {
    cache.put(request, copy);
  });
}

function networkFirstShell(request) {
  return fetch(request)
    .then(function (response) {
      putInCache(request, response);
      return response;
    })
    .catch(function () {
      return caches.match(request).then(function (cached) {
        if (cached) return cached;
        return caches.match(scopeUrl('index.html'));
      });
    });
}

self.addEventListener('message', function (event) {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

self.addEventListener('install', function (event) {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then(function (cache) {
        return cache.addAll([scopeUrl('./'), scopeUrl('index.html')]);
      })
      .then(function () {
        return self.skipWaiting();
      })
  );
});

self.addEventListener('activate', function (event) {
  event.waitUntil(
    caches
      .keys()
      .then(function (keys) {
        return Promise.all(
          keys
            .filter(function (key) {
              return key.indexOf('pen200-notes-') === 0 && key !== CACHE_NAME;
            })
            .map(function (key) {
              return caches.delete(key);
            })
        );
      })
      .then(function () {
        return self.clients.claim();
      })
  );
});

self.addEventListener('fetch', function (event) {
  if (event.request.method !== 'GET') return;
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;

  if (url.pathname.endsWith('/sw.js') || url.pathname.endsWith('sw.js')) {
    event.respondWith(fetch(event.request));
    return;
  }

  if (isAppShellRequest(event.request)) {
    event.respondWith(networkFirstShell(event.request));
    return;
  }

  event.respondWith(
    caches.match(event.request).then(function (cached) {
      if (cached) return cached;
      return fetch(event.request).then(function (response) {
        putInCache(event.request, response);
        return response;
      });
    })
  );
});