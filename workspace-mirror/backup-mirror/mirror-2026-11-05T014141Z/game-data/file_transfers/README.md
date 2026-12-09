# File transfers database
Every uploaded/downloaded user file is registered here: stored path,
SHA-256, size, and virus-scan result. `register.py <path> <upload|download>`
hashes + scans (clamscan when installed). `verify.py <id> <expected-sha256>`
validates the server's transfer-complete signal — the file is only marked
complete when the signal's checksum matches AND the scan is clean.
