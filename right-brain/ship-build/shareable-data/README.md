# Normalized Datapoints — shareable package

Exported: 2026-09-30T02:38:37Z (UTC)
Datapoints: 199

## Schema (normalized-data.json)
Each datapoint: entity, id, type, label, detail, source_db, exported_at.

## Contents
- normalized-data.json — all datapoints in one standard schema
- <source_db>__<table>.csv — per-table CSVs with original columns

## Sources (share-safe only)
crew, requirements, templates, mission-ops, patient-guidance, build-instructions.

## Explicitly excluded (never packaged)
private-books, contacts, health data, security recovery material,
TTS collections, device data, email content.

## Status
STAGED — NOT PUBLISHED. Sharing requires the Captain's explicit tap,
and demo approvals are one-by-one (see DEMO-APPROVAL-WORKFLOW.md).
