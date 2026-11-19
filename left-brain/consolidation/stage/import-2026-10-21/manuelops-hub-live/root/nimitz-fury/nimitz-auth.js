/* USS-NIMITZ-FURY two-step sign-in client. No secrets in this file.
 * Step 1 (first factor): Apple OIDC | Google OIDC | SMS one-time code | email magic link.
 * Step 2 (mandatory second factor): WebAuthn passkey | TOTP authenticator code.
 * Modes:
 *   hub     – served by the hub: calls /api/auth/* (see hub/server/nimitz_auth.py, docs/SECURITY-AUTH.md).
 *             CSRF token from /api/auth/csrf is sent as X-CSRF-Token on every POST.
 *   preview – static site / iOS shell / offline. Simulates both steps so the UI can be reviewed.
 *             Sets a sessionStorage routing hint only. NOT security.
 * Override with ?auth=hub|preview or window.NIMITZ_AUTH = { provider }.
 */
(function () {
  "use strict";
  var cfg = window.NIMITZ_AUTH || {};
  var KEY = "nimitz.boarded";
  var ALLOWED = ["captains-chair.html", "app.html", "index.html"];
  var METHODS = ["apple", "google", "sms", "email"];
  var MFA = ["webauthn", "totp"];
  var $ = function (id) { return document.getElementById(id); };

  function safeNext(v) { return ALLOWED.indexOf(v) !== -1 ? v : "captains-chair.html"; }
  function validEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v || ""); }
  function validPhone(v) { return /^\+?[0-9 ()-]{7,20}$/.test(v || ""); }
  function validCode(v) { return /^[0-9]{6}$/.test(v || ""); }

  function detect() {
    var q = new URLSearchParams(location.search).get("auth");
    if (q === "hub" || q === "preview") return q;
    if (cfg.provider === "hub" || cfg.provider === "preview") return cfg.provider;
    if (/^\/site\//.test(location.pathname) && location.protocol === "https:") return "hub";
    return "preview";
  }
  var mode = detect();
  var status = $("status"), label = $("mode-label"), state = { first: null, pending: false };

  function say(msg, err) { status.className = "status" + (err ? " err" : ""); status.textContent = msg; }

  function post(path, body) {
    return fetch("/api/auth/csrf", { credentials: "same-origin" }).then(function (r) { return r.json(); })
      .then(function (c) {
        return fetch("/api/auth/" + path, { method: "POST", credentials: "same-origin",
          headers: { "Content-Type": "application/json", "X-CSRF-Token": c.csrf }, body: JSON.stringify(body || {}) });
      }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  }

  function toStep2(first) {
    state.first = first; state.pending = true;
    $("step1").hidden = true; $("step2").hidden = false;
    say("Step 1 done (" + first + "). Now confirm with your passkey or authenticator code.");
    var b = document.querySelector('[data-mfa="webauthn"]'); if (b) b.focus();
  }

  function finish(second) {
    var picked = document.querySelector('input[name="dest"]:checked');
    var next = safeNext(picked ? picked.value : "captains-chair.html");
    if (mode === "preview") { try { sessionStorage.setItem(KEY, JSON.stringify({ t: Date.now(), f: state.first, s: second })); } catch (e) {} }
    say("Boarding… two factors verified. Opening " + next + ".");
    location.assign(next);
  }

  function first(method) {
    if (METHODS.indexOf(method) === -1) return;
    if (method === "sms" && !validPhone($("phone").value)) return say("Enter a valid phone number.", true);
    if (method === "email" && !validEmail($("email").value)) return say("Enter a valid email address.", true);
    if (mode === "hub") {
      if (method === "apple" || method === "google") { location.assign("/api/auth/oidc/" + method + "/start"); return; }
      post("otp/send", { channel: method, to: method === "sms" ? $("phone").value : $("email").value })
        .then(function () { $("otp-box").hidden = method !== "sms"; say(method === "sms" ? "Code sent. It expires in 5 minutes." : "Link sent. Open it on this device."); })
        .catch(function () { say("Could not send. Wait a minute and try again.", true); });
      return;
    }
    if (method === "sms") { $("otp-box").hidden = false; $("otp").focus(); return say("Preview: enter any 6 digits."); }
    toStep2(method);
  }

  function verifyOtp() {
    var c = $("otp").value;
    if (!validCode(c)) return say("Enter the 6-digit code.", true);
    if (mode === "hub") return post("otp/verify", { code: c }).then(function () { toStep2("sms"); }).catch(function () { say("That code did not work.", true); });
    toStep2("sms");
  }

  function second(kind) {
    if (!state.pending || MFA.indexOf(kind) === -1) return say("Finish step 1 first.", true);
    if (kind === "totp") {
      var c = $("totp").value;
      if (!validCode(c)) return say("Enter the 6-digit authenticator code.", true);
      if (mode === "hub") return post("totp/verify", { code: c }).then(function () { finish("totp"); }).catch(function () { say("That code did not work.", true); });
      return finish("totp");
    }
    if (mode === "hub" && window.PublicKeyCredential) {
      return post("webauthn/options").then(function (o) {
        var ch = Uint8Array.from(atob(o.challenge.replace(/-/g, "+").replace(/_/g, "/")), function (x) { return x.charCodeAt(0); });
        return navigator.credentials.get({ publicKey: { challenge: ch, rpId: o.rpId, userVerification: "required", timeout: o.timeout } });
      }).then(function (cred) { return post("webauthn/verify", { id: cred.id }); })
        .then(function () { finish("webauthn"); }).catch(function () { say("Passkey check failed. Try the authenticator code.", true); });
    }
    finish("webauthn");
  }

  if (label) label.textContent = mode === "hub" ? "Hub sign-in · two factors required" : "Preview mode · simulated factors, not security";
  var qp = new URLSearchParams(location.search);
  if (qp.get("step") === "2") toStep2(qp.get("first") === "email" ? "email" : "link");
  if (qp.get("err")) say("That sign-in link did not work. Request a new one.", true);
  var preset = new URLSearchParams(location.search).get("next");
  if (preset) { var r = document.querySelector('input[name="dest"][value="' + safeNext(preset) + '"]'); if (r) r.checked = true; }
  Array.prototype.forEach.call(document.querySelectorAll("[data-method]"), function (b) { b.addEventListener("click", function () { first(b.getAttribute("data-method")); }); });
  Array.prototype.forEach.call(document.querySelectorAll("[data-mfa]"), function (b) { b.addEventListener("click", function () { second(b.getAttribute("data-mfa")); }); });
  var vo = $("verify-otp"); if (vo) vo.addEventListener("click", verifyOtp);
  $("signin").addEventListener("submit", function (e) { e.preventDefault(); });

  window.NimitzAuth = {
    provider: mode, ALLOWED: ALLOWED,
    isBoarded: function () { try { return !!sessionStorage.getItem(KEY); } catch (e) { return false; } },
    signOut: function () { try { sessionStorage.removeItem(KEY); } catch (e) {} }
  };
})();
