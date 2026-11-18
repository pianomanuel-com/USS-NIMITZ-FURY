/* Single sign-on page logic. Compares SHA-256(passphrase) with window.PF_GATE.passHash from config.js.
   config.js is written at deploy time and is git-ignored. No passphrase lives in the repo. */
(function () {
  var form = document.getElementById('signon'), msg = document.getElementById('msg');
  var cfg = window.PF_GATE || {};
  var unset = !cfg.passHash || cfg.passHash === '__SET_AT_DEPLOY__';
  function next() {
    var n = new URLSearchParams(location.search).get('next');
    // only same-site relative paths
    if (n && n.charAt(0) === '/' && n.charAt(1) !== '/') return n;
    return 'bridge/index.html';
  }
  try { if (sessionStorage.getItem('pf.session') === '1') { location.replace(next()); return; } } catch (e) {}
  if (unset) msg.textContent = 'Gate not configured. Run the deploy step to write config.js.';
  async function sha256(t) {
    var b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
    return Array.from(new Uint8Array(b)).map(function (x) { return x.toString(16).padStart(2, '0'); }).join('');
  }
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    if (unset) { msg.textContent = 'Gate not configured.'; return; }
    if (!window.crypto || !crypto.subtle) { msg.textContent = 'Needs https or localhost.'; return; }
    var h = await sha256(document.getElementById('pass').value);
    if (h === cfg.passHash) {
      sessionStorage.setItem('pf.session', '1');
      sessionStorage.setItem('pf.who', document.getElementById('who').value || 'Captain');
      location.replace(next());
    } else { msg.textContent = 'Not recognized.'; }
  });
})();
