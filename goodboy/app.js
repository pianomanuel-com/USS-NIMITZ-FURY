const threshold = 3;
let failures = 0;
let locked = false;

const count = document.querySelector("#attempt-count");
const fill = document.querySelector("#attempt-fill");
const message = document.querySelector("#lock-message");
const badge = document.querySelector("#lock-badge");
const failButton = document.querySelector("#fail-button");
const resetButton = document.querySelector("#reset-button");

function render() {
  count.textContent = `${failures} / ${threshold}`;
  fill.style.width = `${(failures / threshold) * 100}%`;
  failButton.disabled = locked;
  if (locked) {
    badge.textContent = "GLOBAL LOCKOUT DEMO";
    badge.className = "pill";
    badge.style.background = "#fff0ed";
    badge.style.color = "#a33a27";
    message.className = "notice locked";
    message.textContent = "Demo lockout active after the third failed attempt. All ordinary user access is denied in this simulation. Captain and SQL-server exceptions remain NOT BOUND and must not be treated as authenticated.";
  } else {
    badge.textContent = "DEMO READY";
    badge.className = "pill neutral";
    message.className = "notice";
    message.textContent = failures === 0
      ? "System open in demo mode. Record three failed attempts to demonstrate the lockout state."
      : `${threshold - failures} failed attempt(s) remain before the demo global lockout.`;
  }
}

failButton.addEventListener("click", () => {
  if (locked) return;
  failures = Math.min(threshold, failures + 1);
  locked = failures >= threshold;
  render();
});

resetButton.addEventListener("click", () => {
  failures = 0;
  locked = false;
  render();
});

render();
