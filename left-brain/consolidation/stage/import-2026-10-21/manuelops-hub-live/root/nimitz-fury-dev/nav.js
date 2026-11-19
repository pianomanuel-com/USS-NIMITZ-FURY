(function(){var b=document.body.getAttribute("data-base")||"./";
var M=[["Bridge","bridge/",[["Bridge","bridge/"],["Captain's Chair","captains-chair.html"]]],
["CI Swim Lanes","ci-lanes.html",[["Lane status 10/16","ci-lanes.html"],["Raw snapshot","archive/files/ci-swimlanes-2026-10-16.md"]]],
["Archive","archive/index.html",[["Artifacts","archive/index.html"],["Captain's Log","archive/captains-log.html"],["Social Imports","archive/social-imports.html"]]],
["Stories","stories.html",[["Swim lane","stories.html"],["Pending Captain's decision","stories.html#pending"]]],
["Carrier Pigeon","carrier-pigeon.html",[["Meta AI (XO #3)","carrier-pigeon.html#meta"],["Meta Muse","carrier-pigeon.html#muse"]]]];
var n=document.getElementById("topnav");if(!n)return;M.forEach(function(m){var d=document.createElement("div");d.className="m";
var a=document.createElement("a");a.href=b+m[1];a.textContent=m[0];d.appendChild(a);var s=document.createElement("div");s.className="sub";
m[2].forEach(function(x){var l=document.createElement("a");l.href=b+x[1];l.textContent=x[0];s.appendChild(l)});d.appendChild(s);
a.addEventListener("click",function(e){if(window.matchMedia("(hover:none)").matches&&!d.classList.contains("open")){e.preventDefault();d.classList.add("open")}});n.appendChild(d)});
document.querySelectorAll("button.copy").forEach(function(btn){btn.addEventListener("click",function(){var t=document.getElementById(btn.getAttribute("data-target")).textContent;
(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){btn.textContent="Copied"},function(){var r=document.createRange();r.selectNode(document.getElementById(btn.getAttribute("data-target")));getSelection().removeAllRanges();getSelection().addRange(r);document.execCommand("copy");btn.textContent="Copied"})})})})();