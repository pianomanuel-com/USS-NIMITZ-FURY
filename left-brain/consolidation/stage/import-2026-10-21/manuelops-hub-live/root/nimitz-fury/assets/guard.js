/* Client-side gate ONLY. Not real security: anyone with the files can read them.
   Every page except index.html loads this first; without a session flag it sends you to sign on. */
(function () {
  var s = document.currentScript, root = (s && s.getAttribute('data-root')) || '/';
  var ok = false;
  try { ok = sessionStorage.getItem('pf.session') === '1'; } catch (e) {}
  if (!ok) {
    var here = location.pathname + location.search + location.hash;
    location.replace(root + 'index.html?next=' + encodeURIComponent(here));
  }
})();
