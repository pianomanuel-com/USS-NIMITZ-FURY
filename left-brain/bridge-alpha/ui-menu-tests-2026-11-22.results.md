UI menu tests — Bridge alpha — 2026-11-22 20:53 UTC
Read-only. No site files modified. No live URLs fetched.

== 1. Three-page site: /home/hatch/workspace/three-page-site ==
--- anchors: /home/hatch/workspace/three-page-site/index.html
  PASS  /home/hatch/workspace/three-page-site/index.html :: href="bridge.html" -> /home/hatch/workspace/three-page-site/bridge.html
  PASS  /home/hatch/workspace/three-page-site/index.html :: href="index.html" -> /home/hatch/workspace/three-page-site/index.html
  PASS  /home/hatch/workspace/three-page-site/index.html :: href="listen.html" -> /home/hatch/workspace/three-page-site/listen.html
--- anchors: /home/hatch/workspace/three-page-site/bridge.html
  PASS  /home/hatch/workspace/three-page-site/bridge.html :: href="bridge.html" -> /home/hatch/workspace/three-page-site/bridge.html
  PASS  /home/hatch/workspace/three-page-site/bridge.html :: href="index.html" -> /home/hatch/workspace/three-page-site/index.html
  PASS  /home/hatch/workspace/three-page-site/bridge.html :: href="listen.html" -> /home/hatch/workspace/three-page-site/listen.html
--- anchors: /home/hatch/workspace/three-page-site/listen.html
  PASS  /home/hatch/workspace/three-page-site/listen.html :: href="bridge.html" -> /home/hatch/workspace/three-page-site/bridge.html
  PASS  /home/hatch/workspace/three-page-site/listen.html :: href="index.html" -> /home/hatch/workspace/three-page-site/index.html
  PASS  /home/hatch/workspace/three-page-site/listen.html :: href="listen.html" -> /home/hatch/workspace/three-page-site/listen.html
--- listen tracks (JS-built): /home/hatch/workspace/three-page-site/listen.html
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-01.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-02.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-03.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-04.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-05.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-06.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-07.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-08.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-09.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-10.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-11.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-12.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-13.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-14.mp3
  PASS  /home/hatch/workspace/three-page-site/listen.html :: audio/USS-NIMITZ-FURY-15.mp3

== 2. Bridge artifacts ==
--- anchors: /home/hatch/workspace/ts-spaces/the-bridge/index.html
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#armed-services" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#cameraControl" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#command-chain" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#locationControl" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#log-title" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#micControl" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#originThread" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#promptDesk" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#sessionLog" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-crew" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-database" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-jira" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-security" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-signin" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-sqa" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#station-voyage" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="#thesis-lens" (fragment id present)
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="assets/sign-in-demo.html" -> /home/hatch/workspace/ts-spaces/the-bridge/assets/sign-in-demo.html
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="assets/site-database-demo.html" -> /home/hatch/workspace/ts-spaces/the-bridge/assets/site-database-demo.html
  PASS  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="assets/starship-voyage.html" -> /home/hatch/workspace/ts-spaces/the-bridge/assets/starship-voyage.html
  SKIP  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="data:," (data: placeholder, not a file link)
  SKIP  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="https://fonts.googleapis.com" (external URL, not fetched)
  SKIP  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="https://fonts.googleapis.com/css2?family=Oxanium:wght@500;600;700&family=Public+Sans:wght@400;500;600;700&display=swap" (external URL, not fetched)
  SKIP  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="https://fonts.gstatic.com" (external URL, not fetched)
  SKIP  /home/hatch/workspace/ts-spaces/the-bridge/index.html :: href="https://soundcloud.com/pianomanuel" (external URL, not fetched)

--- data-nav views: /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="bridge" -> id="view-bridge"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="door" -> id="view-door"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="login" -> id="view-login"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-645" -> id="view-story-645"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-646" -> id="view-story-646"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-647" -> id="view-story-647"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-648" -> id="view-story-648"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-649" -> id="view-story-649"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-650" -> id="view-story-650"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-651" -> id="view-story-651"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-652" -> id="view-story-652"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-653" -> id="view-story-653"
  PASS  /home/hatch/workspace/ts-spaces/bridge-login-flow/index.html :: data-nav="story-654" -> id="view-story-654"

--- tab panels: /home/hatch/workspace/ts-spaces/bridge-animations/index.html
  PASS  /home/hatch/workspace/ts-spaces/bridge-animations/index.html :: tab panel "b3Panel" (id present)
  PASS  /home/hatch/workspace/ts-spaces/bridge-animations/index.html :: tab panel "evePanel" (id present)
  PASS  /home/hatch/workspace/ts-spaces/bridge-animations/index.html :: tab panel "flyPanel" (id present)
  PASS  /home/hatch/workspace/ts-spaces/bridge-animations/index.html :: tab panel "ttsPanel" (id present)

== Summary ==
PASS: 61
FAIL: 0
SKIP: 5 (external URLs and data: placeholders, not fetched)
All checked menu links resolve.
