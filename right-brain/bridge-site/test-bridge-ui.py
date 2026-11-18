#!/usr/bin/env python3
"""Bridge UI Test Suite — validates the USS-NIMITZ-FURY bridge app interface.
Tests: structure, stations, panels, embeds, keyboard nav, links, responsive.
"""
import re, sys

HTML_PATH = '/home/hatch/workspace/bridge-site/index.html'

def load():
    with open(HTML_PATH) as f:
        return f.read()

results = []
def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((status, name, detail))
    print(f"[{status}] {name}" + (f" — {detail}" if detail and status=="FAIL" else ""))

def main():
    html = load()

    # 1. Document structure
    check("DOCTYPE present", html.strip().startswith('<!DOCTYPE html>'))
    check("HTML closes properly", html.rstrip().endswith('</html>'))
    check("Has <head> and <body>", '<head>' in html and '<body' in html and '</body>' in html)
    check("Title contains USS-NIMITZ-FURY", 'USS-NIMITZ-FURY' in html)

    # 2. Five stations
    stations = re.findall(r'data-station="(\w+)"', html)
    check("Exactly 5 stations", len(stations) == 5, f"found {len(stations)}: {stations}")
    for s in ['music', 'podcast', 'about', 'photos', 'contact']:
        check(f"Station '{s}' exists", s in stations)

    # 3. Station labels (Helm, Comms, Captain, Science, Ops)
    for label in ['Helm', 'Comms', 'Captain', 'Science', 'Ops']:
        check(f"Label '{label}' present", label in html)

    # 4. Content panels
    check("Panel container exists", 'id="panel"' in html or 'class="panel"' in html or 'panel' in html.lower())
    check("Close button exists", 'close' in html.lower())

    # 5. SoundCloud embed
    check("SoundCloud embed present", 'w.soundcloud.com/player' in html)
    check("SoundCloud profile link", 'soundcloud.com/pianomanuel' in html)

    # 6. Merged content (from :8444 site)
    check("Music bio merged", 'Music is the first profession' in html)
    check("Northwestern 1988", 'Northwestern University in 1988' in html)
    check("Monopoly content", 'Monopoly' in html)
    check("Copyright line", 'Never for sale' in html)
    check("ManuelOps mentioned", 'ManuelOps' in html)

    # 7. Contact links
    check("Email link", 'pianomanuel@gmail.com' in html)
    check("LinkedIn link", 'linkedin.com/in/pianomanuel' in html)
    check("Instagram link", 'instagram.com/pianomanuel' in html)

    # 8. Keyboard navigation
    check("Keyboard handler", 'keydown' in html or 'keyCode' in html or 'key ===' in html)

    # 9. Responsive CSS
    check("Viewport meta", 'viewport' in html)
    check("Media queries", '@media' in html)

    # 10. No forbidden tech (per requirements: no 3D, no WebGL)
    check("No Three.js", 'three.js' not in html.lower() and 'threejs' not in html.lower())
    check("No WebGL", 'webgl' not in html.lower())

    # 11. Script integrity
    check("Script tag closes", html.count('<script') == html.count('</script>'))
    check("Style tag closes", html.count('<style') == html.count('</style>'))

    # Summary
    passed = sum(1 for r in results if r[0] == "PASS")
    failed = sum(1 for r in results if r[0] == "FAIL")
    print(f"\n{'='*40}")
    print(f"Results: {passed} passed, {failed} failed out of {len(results)}")
    if failed:
        print("\nFailed tests:")
        for s, n, d in results:
            if s == "FAIL":
                print(f"  - {n}: {d}")
    return 0 if failed == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
