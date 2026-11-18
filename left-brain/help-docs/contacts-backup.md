# Contacts backup

## What it is

The protection plan for Robert's address book: regular, end-to-end encrypted backups of the full contact set, with verified integrity, so nothing is ever lost to a sync glitch again.

## The rule

- The **iPhone is authoritative** for contacts. It is the source of truth; backups mirror it.
- **Robert holds the encryption keys.** Backups are encrypted before they ever move; key copies live only on Google Drive, OneDrive, and iCloud (his storage boundary).
- After a backup is verified, the **plaintext is shredded** — only the encrypted copy survives.
- **Standing rule: never touch live contacts until Robert clarifies.** The request to "Update all contacts" is still open — nothing gets changed on the live set without his say-so.

## What the latest backups cover

- The full settled iPhone contact set (thousands of contacts), including emails and phone numbers — encrypted, integrity-checked, and round-trip verified.

## How to use it

- To make a fresh backup: ask Eve to run the contacts backup.
- To check a backup: the set carries an integrity report — ask Eve for it.
- To restore: decrypt with Robert's key and import. Ask Eve; she'll walk through it.

## Where the files live

- Backup scripts and archives: ask Eve for the current backup location (they're stored encrypted).
- Contacts work area: the device-data daemon store mirrors the same contact source the iPhone exposes.

## Honest limits

- A backup protects against loss; it can't fix bad data. Cleanup decisions (duplicates, merges) stay with Robert.
- **Contact URL/website fields cannot be edited by any tool** — not by search, not by export. That field can only be changed by hand in the iPhone Contacts app itself.
- iCloud contacts are a separate set; changes there require the iPad/iCloud path and Robert's direction.
