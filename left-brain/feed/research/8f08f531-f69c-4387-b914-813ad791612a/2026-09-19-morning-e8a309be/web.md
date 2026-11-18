Beat: web
Angle: The prompt is a general interests feed with no call for mail or calendar, so web is the primary fitting lane and its recent prints show live stories.

## npm adds stage-only tokens for safer automation
npm now offers a “Read and write (stage only)” granular access token, so an automated workflow stages a package version for review without ever publishing it straight to the registry. [GitHub](https://github.blog/changelog/2026-09-18-stage-only-npm-tokens-for-safer-automation/) released the option on September 18 as the bridge toward npm's January 2027 removal of direct publishing through bypass-2FA tokens, and the migration is genuinely cheap: opt-in, nothing about your existing tokens changes, just a workflow swap to `npm stage publish`. The one caveat worth knowing: stage-only tokens keep other write powers like moving dist-tags, so treat them like any secret.
- https://github.blog/changelog/2026-09-18-stage-only-npm-tokens-for-safer-automation/ (published 2026-09-18)
