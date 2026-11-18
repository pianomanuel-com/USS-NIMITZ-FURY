# Trunk staging — Parallel One additions

**Staged:** 2026-09-20 by Lieutenant Commander Eve
**Rule:** additive-only. Nothing here modifies or deletes any existing trunk file.

## Contents

- `bridge.html` — static start page ("The Bridge"): opens silent, Add Music button + music toggle linking `https://soundcloud.com/pianomanuel`, Sound of Music quote placeholder awaiting the Captain's pick, permission-gated camera/microphone/location notes, copyright footer. Mirrors the private `the-bridge` artifact's contract without duplicating its build.

## Push discipline

- Staged only. **Nothing is pushed to the regular trunk (GitHub `main`) without the Captain's explicit tap.**
- No databases, no contacts, no credentials in this bundle — per the trunk-push boundary.
- PMC-129 (publish pianomanuel.com) remains the gate for anything public; this staging does not publish.

## Captain's calls pending

1. The exact Sound of Music quote for the page.
2. Tap to push (as a branch + PR, honoring the main-protection rule), or keep staged.
