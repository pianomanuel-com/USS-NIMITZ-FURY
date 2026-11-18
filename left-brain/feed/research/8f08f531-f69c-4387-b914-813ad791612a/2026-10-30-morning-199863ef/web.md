Beat: web
Angle: Web is the only lane that fits the 'my site' prompt, and it keeps finding fresh site security, visibility and analytics stories worth printing.

## WordPress 7.1.4 patches unauthenticated upgrade-window RCE
The flaw lives in the predictable staging directory under wp-content/upgrade used during full-package core updates, which stayed open only seconds in lab tests. [Wordfence](https://www.wordfence.com/blog/2026/10/wordpress-7-1-4-security-release-rce/) logged more than 18,500 requests hunting staged setup-config.php paths in the first 21 hours, so confirm Dashboard > Updates shows the patched release.
- https://www.wordfence.com/blog/2026/10/wordpress-7-1-4-security-release-rce/ (published 2026-10-29)
