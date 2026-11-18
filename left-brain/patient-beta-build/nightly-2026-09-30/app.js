/* Phoenix Walk — nightly build 2026-09-30
   Dependency-free. Local only: state lives in localStorage, nothing leaves the device. */
(function () {
  "use strict";

  var STORE_KEY = "phoenix-walk-nightly-2026-09-30";

  /* ---------- tiny state store ---------- */
  function loadState() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (raw) return JSON.parse(raw);
    } catch (e) { /* private mode etc. — run stateless */ }
    return {};
  }
  function saveState() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch (e) {}
  }
  var state = Object.assign({
    speakOn: false,
    largerText: false,
    feeling: null,
    feelingDate: null,
    routine: {},      // id -> true
    routineDate: null,
    anchorIndex: null,
    anchorDate: null
  }, loadState());

  function todayStr() {
    var d = new Date();
    return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate();
  }
  // New day? Gently reset the daily bits.
  if (state.feelingDate !== todayStr()) { state.feeling = null; state.feelingDate = todayStr(); }
  if (state.routineDate !== todayStr()) { state.routine = {}; state.routineDate = todayStr(); }
  saveState();

  /* ---------- speech ---------- */
  var synth = ("speechSynthesis" in window) ? window.speechSynthesis : null;
  var reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function stopSpeaking() { if (synth) synth.cancel(); }

  function speak(text) {
    if (!state.speakOn || !synth || !text) return;
    stopSpeaking();
    var u = new SpeechSynthesisUtterance(text);
    u.rate = 0.92;
    u.pitch = 1;
    synth.speak(u);
  }

  function screenSpeechText(section) {
    var bits = [];
    section.querySelectorAll("[data-speak]").forEach(function (el) { bits.push(el.textContent.trim()); });
    var extra = section.querySelector("[data-speak-extra]");
    return bits.join(" ");
  }

  /* ---------- screen router: one thing per screen ---------- */
  var screens = Array.prototype.slice.call(document.querySelectorAll(".screen"));
  var history = ["screen-welcome"];
  var backBtn = document.getElementById("btn-back");

  function showScreen(id, push) {
    stopSpeaking();
    screens.forEach(function (s) { s.hidden = (s.id !== id); });
    var active = document.getElementById(id);
    if (!active) return;
    if (push !== false) {
      if (history[history.length - 1] !== id) history.push(id);
    }
    backBtn.hidden = (history.length < 2);
    window.scrollTo(0, 0);
    var h = active.querySelector("h1");
    if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
    speak(screenSpeechText(active));
    if (id === "screen-anchor") renderAnchor();
    if (id === "screen-routine") renderRoutine();
  }

  backBtn.addEventListener("click", function () {
    if (history.length > 1) {
      history.pop();
      showScreen(history[history.length - 1], false);
    }
  });

  document.querySelectorAll("[data-goto]").forEach(function (btn) {
    btn.addEventListener("click", function () { showScreen(btn.getAttribute("data-goto")); });
  });

  document.getElementById("btn-settings").addEventListener("click", function () { showScreen("screen-settings"); });
  document.getElementById("btn-settings-done").addEventListener("click", function () {
    // return to wherever we came from
    if (history.length > 1) { history.pop(); showScreen(history[history.length - 1], false); }
    else showScreen("screen-welcome");
  });

  /* ---------- feeling ---------- */
  var feelingWords = {
    good: "Good. Let's walk with that.",
    okay: "Okay is honest. One step at a time.",
    rough: "Rough days are real. Be gentle with yourself today. The calm space is here if you want it."
  };
  var feelingResponse = document.getElementById("feeling-response");
  var feelingNext = document.getElementById("btn-feeling-next");

  document.querySelectorAll("[data-feeling]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll("[data-feeling]").forEach(function (b) { b.setAttribute("aria-pressed", "false"); b.classList.remove("is-on"); });
      btn.setAttribute("aria-pressed", "true");
      btn.classList.add("is-on");
      var f = btn.getAttribute("data-feeling");
      state.feeling = f; state.feelingDate = todayStr(); saveState();
      feelingResponse.textContent = feelingWords[f];
      feelingNext.hidden = false;
      speak(feelingWords[f]);
    });
  });

  /* ---------- anchor of the day (synthetic demo content) ---------- */
  var anchors = [
    "A quiet morning. Sunlight on the keys. The first chord of the day, played slowly.",
    "Somewhere, a choir is warming up. The room hums before a single note is sung.",
    "Rain on the window. A good day to remember that growing things need water.",
    "An old friend's laugh, remembered out of nowhere. Keep it. It is yours.",
    "The smell of fresh bread. Small things have carried people through worse days.",
    "Evening light across the water. The day did what it could. So did you.",
    "A blank page, and a pen that still works. Tomorrow gets a first line."
  ];

  function pickAnchorIndex() {
    if (state.anchorDate === todayStr() && state.anchorIndex !== null) return state.anchorIndex;
    // Deterministic per day so "today's anchor" is stable; "Another one" shuffles.
    var d = new Date();
    var idx = (d.getFullYear() * 372 + (d.getMonth() + 1) * 31 + d.getDate()) % anchors.length;
    state.anchorIndex = idx; state.anchorDate = todayStr(); saveState();
    return idx;
  }

  function renderAnchor() {
    var el = document.getElementById("anchor-text");
    el.textContent = "\u201C" + anchors[pickAnchorIndex()] + "\u201D";
  }
  document.getElementById("btn-anchor-next-memory").addEventListener("click", function () {
    state.anchorIndex = (pickAnchorIndex() + 1 + Math.floor(Math.random() * (anchors.length - 1))) % anchors.length;
    saveState();
    renderAnchor();
    speak(document.getElementById("anchor-text").textContent);
  });

  /* ---------- routine ---------- */
  var routineItems = [
    { id: "daylight", label: "Step into the daylight for a moment" },
    { id: "water", label: "Drink a glass of water" },
    { id: "rest", label: "Rest when your body asks" },
    { id: "kind", label: "Do one small, kind thing" }
  ];
  var routineList = document.getElementById("routine-list");
  var routineResponse = document.getElementById("routine-response");

  function renderRoutine() {
    routineList.innerHTML = "";
    routineItems.forEach(function (item) {
      var done = !!state.routine[item.id];
      var b = document.createElement("button");
      b.type = "button";
      b.className = "big-btn routine-item slant" + (done ? " is-on" : "");
      b.setAttribute("aria-pressed", done ? "true" : "false");
      var label = document.createElement("span");
      label.className = "routine-label";
      label.textContent = item.label;
      var mark = document.createElement("span");
      mark.className = "done-mark";
      mark.setAttribute("aria-hidden", "true");
      mark.textContent = "\u2713";
      b.appendChild(mark);
      b.appendChild(label);
      b.addEventListener("click", function () {
        state.routine[item.id] = !state.routine[item.id];
        saveState();
        renderRoutine();
        updateRoutineResponse(true);
      });
      routineList.appendChild(b);
    });
    updateRoutineResponse(false);
  }

  function updateRoutineResponse(announce) {
    var done = routineItems.filter(function (i) { return state.routine[i.id]; }).length;
    var msg;
    if (done === 0) msg = "";
    else if (done < routineItems.length) msg = done + " of " + routineItems.length + " \u2014 nice and easy.";
    else msg = "All four. Well walked today.";
    routineResponse.textContent = msg;
    if (announce && msg) speak(msg);
  }

  /* ---------- calm space: slow breathing ---------- */
  var breathCircle = document.getElementById("breath-circle");
  var breathWord = document.getElementById("breath-word");
  var btnBreathStart = document.getElementById("btn-breath-start");
  var btnBreathStop = document.getElementById("btn-breath-stop");
  var btnCalmNext = document.getElementById("btn-calm-next");
  var breathManualRow = document.getElementById("breath-manual-row");
  var breathTimers = [];
  var breathRunning = false;

  function clearBreathTimers() {
    breathTimers.forEach(clearTimeout);
    breathTimers = [];
  }
  function later(ms, fn) { breathTimers.push(setTimeout(fn, ms)); }

  var manualSteps = ["Breathe in \u2026", "Hold \u2026", "Breathe out \u2026"];
  var manualIdx = 0;

  function stopBreathing(done) {
    breathRunning = false;
    clearBreathTimers();
    stopSpeaking();
    breathCircle.classList.remove("grow", "shrink");
    btnBreathStart.hidden = false;
    btnBreathStop.hidden = true;
    if (done) {
      breathWord.textContent = "Well done.";
      speak("Well done.");
      btnCalmNext.hidden = false;
    } else {
      breathWord.textContent = "Ready?";
    }
  }

  function guidedRound(round) {
    if (!breathRunning) return;
    if (round > 3) { stopBreathing(true); return; }
    breathWord.textContent = "Breathe in\u2026";
    speak("Breathe in.");
    breathCircle.classList.remove("shrink");
    breathCircle.classList.add("grow");
    later(4000, function () {
      if (!breathRunning) return;
      breathWord.textContent = "Hold\u2026";
      later(2000, function () {
        if (!breathRunning) return;
        breathWord.textContent = "Breathe out\u2026";
        speak("Breathe out.");
        breathCircle.classList.remove("grow");
        breathCircle.classList.add("shrink");
        later(6000, function () { guidedRound(round + 1); });
      });
    });
  }

  btnBreathStart.addEventListener("click", function () {
    btnBreathStart.hidden = true;
    btnBreathStop.hidden = false;
    btnCalmNext.hidden = true;
    breathRunning = true;
    if (reducedMotion) {
      // No animation: the user advances each breath by hand. Same calm, no motion.
      breathManualRow.hidden = false;
      manualIdx = 0;
      breathWord.textContent = "Tap \u201CNext breath\u201D when you are ready.";
      speak("Tap Next breath when you are ready.");
    } else {
      breathManualRow.hidden = true;
      guidedRound(1);
    }
  });

  btnBreathStop.addEventListener("click", function () {
    breathManualRow.hidden = true;
    stopBreathing(false);
  });

  document.getElementById("btn-breath-next").addEventListener("click", function () {
    var words = ["Breathe in\u2026", "Hold\u2026", "Breathe out\u2026", "Rest\u2026"];
    breathWord.textContent = words[manualIdx % words.length];
    speak(words[manualIdx % words.length].replace("\u2026", "."));
    manualIdx++;
    if (manualIdx >= 12) { // four slow cycles by hand
      breathManualRow.hidden = true;
      stopBreathing(true);
    }
  });

  /* ---------- reach someone (demo: nothing dials out) ---------- */
  var reachCopy = {
    caregiver: "Demo only. In the finished app, this button would call your caregiver \u2014 the number Robert approves. No call was placed.",
    loved: "Demo only. In the finished app, this button would call your loved one \u2014 the number Robert approves. No call was placed.",
    emergency: "This would call 911. Because this is a demo, no call will be placed. If this were a real emergency, call 911 on your phone now."
  };
  var backdrop = document.getElementById("dialog-backdrop");
  var dialogText = document.getElementById("dialog-text");
  var lastFocus = null;

  function openDialog(text) {
    lastFocus = document.activeElement;
    dialogText.textContent = text;
    backdrop.hidden = false;
    document.getElementById("dialog-ok").focus();
    speak(text);
  }
  function closeDialog() {
    backdrop.hidden = true;
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  document.querySelectorAll("[data-reach]").forEach(function (btn) {
    btn.addEventListener("click", function () { openDialog(reachCopy[btn.getAttribute("data-reach")]); });
  });
  document.getElementById("dialog-ok").addEventListener("click", closeDialog);
  backdrop.addEventListener("click", function (e) { if (e.target === backdrop) closeDialog(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !backdrop.hidden) closeDialog();
  });

  /* ---------- settings ---------- */
  var toggleSpeak = document.getElementById("toggle-speak");
  var btnSpeak = document.getElementById("btn-speak");

  function applySpeak() {
    [toggleSpeak, btnSpeak].forEach(function (b) { b.setAttribute("aria-pressed", state.speakOn ? "true" : "false"); });
    toggleSpeak.textContent = state.speakOn ? "On" : "Off";
    btnSpeak.setAttribute("aria-label", "Read screens aloud: " + (state.speakOn ? "on" : "off"));
    if (!state.speakOn) stopSpeaking();
  }
  function flipSpeak() {
    state.speakOn = !state.speakOn;
    saveState();
    applySpeak();
    if (state.speakOn) {
      var active = document.querySelector(".screen:not([hidden])");
      if (active) speak(screenSpeechText(active));
    }
  }
  toggleSpeak.addEventListener("click", flipSpeak);
  btnSpeak.addEventListener("click", flipSpeak);

  var toggleText = document.getElementById("toggle-textsize");
  function applyTextSize() {
    document.body.classList.toggle("larger-text", state.largerText);
    toggleText.setAttribute("aria-pressed", state.largerText ? "true" : "false");
    toggleText.textContent = state.largerText ? "On" : "Off";
  }
  toggleText.addEventListener("click", function () {
    state.largerText = !state.largerText;
    saveState();
    applyTextSize();
  });

  document.getElementById("btn-reset-day").addEventListener("click", function () {
    state.feeling = null;
    state.routine = {};
    saveState();
    feelingResponse.textContent = "";
    feelingNext.hidden = true;
    document.querySelectorAll("[data-feeling]").forEach(function (b) { b.setAttribute("aria-pressed", "false"); b.classList.remove("is-on"); });
    renderRoutine();
    openDialog("Today is cleared. A fresh start, whenever you are ready.");
  });

  /* ---------- init ---------- */
  applySpeak();
  applyTextSize();
  showScreen("screen-welcome", false);
})();
