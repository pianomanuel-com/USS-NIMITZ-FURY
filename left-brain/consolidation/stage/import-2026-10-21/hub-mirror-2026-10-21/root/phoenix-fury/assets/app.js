(function () {
  var b = document.getElementById('signout');
  if (b) b.addEventListener('click', function () {
    try { sessionStorage.removeItem('pf.session'); sessionStorage.removeItem('pf.who'); } catch (e) {}
    var a = document.querySelector('a.mark'); var root = a ? a.getAttribute('href').replace(/bridge\/index\.html$/, '') : '';
    location.replace(root + 'index.html');
  });
  if ('serviceWorker' in navigator) {
    var s = document.querySelector('link[rel=manifest]');
    var root = s ? s.getAttribute('href').replace(/manifest\.json$/, '') : '';
    navigator.serviceWorker.register(root + 'sw.js', { scope: root || './' }).catch(function () {});
  }
})();
