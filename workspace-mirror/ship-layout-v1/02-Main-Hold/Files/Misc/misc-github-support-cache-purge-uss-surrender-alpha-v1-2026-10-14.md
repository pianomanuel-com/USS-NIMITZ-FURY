# GitHub Support request — cache purge for deleted `alpha` branch

Repo: **pianomanuel/uss-surrender** (public)
File: submit at https://support.github.com/ (sign in as pianomanuel) → "Contact Support" → topic "Report abuse or spam" is NOT this; use **"My account / repositories"** → describe as below.
Prepared: 2026-10-14 (evening EDT). Robert: paste the "Message to send" section, fill the two bracketed fields, send.

## Message to send

Subject: Request cache purge for deleted branch — pianomanuel/uss-surrender, branch `alpha`

Hello GitHub Support,

I am the owner of the public repository **pianomanuel/uss-surrender**.

On 2026-10-14 at approximately 12:47 PM US Eastern, I **deleted the `alpha` branch** of that repository. Before deletion, that branch contained the full text of my own copyrighted adult fiction (the "Surrender" trilogy, marked in-file "Private. For Robert only. Never publish.", © 2026 Joseph Robert Manuel, IV). It was published to that branch in error; deleting the branch was the correction. The current default branch (`main`, commit 9779b580a563eeff0724d7bafccbe4bc2e87e212) does **not** contain this text — only small stub/pointer files remain.

Please:

1. Purge cached views of the deleted `alpha` branch — blob pages, raw file CDN caches, and commit pages for refs that existed only on `alpha`.
2. Remove the deleted branch's file contents from GitHub code search results.
3. Confirm back to me when the purge is complete.

Contact email: [pianomanuel@gmail.com]
GitHub username: pianomanuel

Thank you,
Joseph Robert Manuel, IV

## Notes for Robert (do NOT paste these to Support)

- What this fixes: anyone who had the old blob/raw/commit URLs bookmarked may still get served the deleted branch's content from GitHub's caches. The branch itself is gone — verified off the branch list on 2026-10-14.
- What this does NOT fix: if someone cloned the repo or saved a commit SHA while the branch was public, those copies are outside GitHub's control. At last check the repo showed 0 forks. There is no indication anyone copied it — this is precaution, not confirmed exposure.
- Nothing else to do on the repo: `main` is clean (only stub files), and the live Pages site (pianomanuel.github.io/uss-surrender/alpha/) carries only the public card — "No secret on this page" — verified 2026-10-14 evening.
- Keep this file; if Support asks for the deleted branch's commit SHAs, say the word and they can be pulled from the local git history.
