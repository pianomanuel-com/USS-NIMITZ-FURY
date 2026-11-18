# PDF Catalog

SQLite database of all of Robert's PDFs, built 2026-09-16.

- Database: `pdf-catalog.sqlite3`
- Tables:
  - `sources` — where PDFs were scanned from: `local` (workspace), `google_drive`, `onedrive` (scan pending)
  - `pdfs` — one row per PDF: source, name, location (local path or Drive link), size, modified/created times, page count, title, author, SHA-256 fingerprint, notes
- Current contents: 16 PDFs — 1 local (weekly stand-up report), 15 on Google Drive (Gloria scores, life resume, reports, household/clinical records).
- Rebuild: `python3 build_pdf_catalog.py` from this folder (script saved durably here 2026-09-16).
- Next: scan OneDrive for PDFs and add them under source `onedrive`.
