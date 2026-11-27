import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const app = await readFile(new URL("../app.js", import.meta.url), "utf8");
const html = await readFile(new URL("../index.html", import.meta.url), "utf8");

test("Goodboy page is explicitly a private prototype", () => {
  assert.match(html, /noindex,nofollow/);
  assert.match(html, /UI prototype only/);
  assert.match(html, /PUBLIC DNS: OFF/);
});

test("lockout threshold is three failures in the simulator", () => {
  assert.match(app, /const threshold = 3/);
  assert.match(app, /locked = failures >= threshold/);
});

test("the UI never represents unverified exceptions as bound identities", () => {
  assert.match(html, /Captain \/ owner/);
  assert.match(html, /Trusted SQL server identity/);
  assert.equal((html.match(/NOT BOUND/g) || []).length, 2);
  assert.match(app, /must not be treated as authenticated/);
});

test("lockout demo has a reset path and disables further failed attempts", () => {
  assert.match(app, /failButton\.disabled = locked/);
  assert.match(app, /failures = 0/);
  assert.match(app, /locked = false/);
});
