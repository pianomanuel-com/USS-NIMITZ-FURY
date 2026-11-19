/* DEPLOY-TIME ONLY (2026-10-08 ET). Never commit. No secret here.
   The pianomanuel.com:8444 hub already requires its own server-side sign-in (session cookie)
   before any file under /phoenix-fury/ is served. So this client gate is CONFIRM-ONLY:
   the passphrase box is hidden and "SIGN ON" lets the Captain through to the Bridge.
   passHash below is SHA-256 of the empty string (a known public value, not a password). */
window.PF_GATE = { passHash: 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', mode: 'hub-session-confirm' };
(function () {
  var p = document.getElementById('pass');
  if (p) {
    p.required = false; p.value = ''; p.style.display = 'none';
    var l = document.querySelector('label[for="pass"]'); if (l) l.style.display = 'none';
  }
  var b = document.querySelector('#signon button[type="submit"]'); if (b) b.textContent = 'SIGN ON TO THE BRIDGE';
  var f = document.querySelector('.signon .fine');
  if (f) f.textContent = 'Signed in through the pianomanuel.com hub. Tap Sign On to report to the Bridge.';
})();
