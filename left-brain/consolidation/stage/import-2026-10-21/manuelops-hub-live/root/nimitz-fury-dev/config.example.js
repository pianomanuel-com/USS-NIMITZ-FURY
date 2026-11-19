/* Copy to config.js AT DEPLOY TIME ONLY (config.js is git-ignored).
   passHash = SHA-256 hex of the passphrase, e.g.:  printf %s 'your phrase' | shasum -a 256
   Never commit config.js or the passphrase. */
window.PF_GATE = { passHash: '__SET_AT_DEPLOY__' };
