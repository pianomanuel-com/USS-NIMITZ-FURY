Beat: web
Angle: Web directly fits the reader's interests in software testing, dev tools, and music tech and has printed six straight hours, so it holds this hour's best chance of a story that belongs.

## GitHub's new SSH rules take effect October 14
The new floor is 3072 bits for any RSA key uploaded from October 14, while SHA-1 signatures (`ssh-rsa`) and the `diffie-hellman-group-exchange-sha256` key exchange hit brownouts on November 4 and December 9, then full removal on January 13, 2027, [per GitHub's September 22 announcement](https://github.blog/changelog/2026-09-22-security-improvements-for-ssh/). HTTPS remotes are untouched; existing RSA keys need no replacement as long as the client signs with SHA-2 (OpenSSH 7.2p1 or later does this automatically), and `ssh -T git@github.com` [verifies where each machine stands](https://www.nandann.com/blog/github-ssh-2026-rsa-sha1-mlkem-migration).
- https://github.blog/changelog/2026-09-22-security-improvements-for-ssh/ (published 2026-09-22)
- https://www.nandann.com/blog/github-ssh-2026-rsa-sha1-mlkem-migration (published 2026-09-23)
