#!/usr/bin/env python3
"""Build the LPM 1,200 staging dataset and compute overlap vs the Dec 1 corpus."""
import json, os, collections

TMP = os.path.expanduser("~/workspace/stories-board/lpm1200-tmp")
OUT_JSON = os.path.expanduser("~/workspace/stories-board/site-stories-lpm1200-2026-12-02.json")
OUT_MANIFEST = os.path.expanduser("~/workspace/stories-board/site-stories-lpm1200-2026-12-02.manifest.md")

header = json.load(open(os.path.join(TMP, "header.json")))["values"][0]
rows = []
for f in sorted(os.listdir(TMP)):
    if f.startswith("rows_"):
        rows.extend(json.load(open(os.path.join(TMP, f))).get("values", []))
print("raw rows:", len(rows))

records = []
for r in rows:
    vals = (r + [""] * len(header))[:len(header)]
    rec = dict(zip(header, vals))
    records.append({
        "id": rec["ID"],
        "title": rec["Title"],
        "category": rec["Category"],
        "as_a": rec["As a"],
        "i_want": rec["I want"],
        "so_that": rec["So that"],
        "acceptance_criteria": rec["Acceptance Criteria"],
        "testable_metric": rec["Testable Metric"],
        "priority": rec["Priority"],
        "source": "lpm-1200",
        "lpm_source": rec["Source"],
    })

# sanity: empty titles / ids
empty_title = [r for r in records if not r["title"].strip()]
empty_id = [r for r in records if not r["id"].strip()]
print("empty titles:", len(empty_title), "empty ids:", len(empty_id))

# duplicate titles within LPM
tc = collections.Counter(r["title"] for r in records)
dup_in_lpm = {t: n for t, n in tc.items() if n > 1}
print("duplicate titles inside LPM:", len(dup_in_lpm), "extra rows:", sum(n - 1 for n in dup_in_lpm.values()))
idc = collections.Counter(r["id"] for r in records)
dup_ids = {t: n for t, n in idc.items() if n > 1}
print("duplicate ids inside LPM:", len(dup_ids))

# overlap vs Dec 1 corpus (exact title match)
dec1 = json.load(open(os.path.expanduser("~/workspace/stories-board/site-stories-2026-12-01.json")))
dec1_titles = {r["title"] for r in dec1}
dec1_titles_lower = {t.lower() for t in dec1_titles}
exact = [r for r in records if r["title"] in dec1_titles]
ci_only = [r for r in records if r["title"] not in dec1_titles and r["title"].lower() in dec1_titles_lower]
new = [r for r in records if r["title"] not in dec1_titles and r["title"].lower() not in dec1_titles_lower]
print("exact title overlap:", len(exact))
print("case-insensitive-only overlap:", len(ci_only))
print("new titles:", len(new))

# category + priority breakdown
print("categories:", dict(collections.Counter(r["category"] for r in records)))
print("priorities:", dict(collections.Counter(r["priority"] for r in records)))
print("lpm_source values:", dict(collections.Counter(r["lpm_source"] for r in records)))
print("id sample:", [r["id"] for r in records[:5]])
print("id range:", records[0]["id"], "->", records[-1]["id"])
# field fill rates
for k in ["category","as_a","i_want","so_that","acceptance_criteria","testable_metric","priority"]:
    print(f"filled {k}: {sum(1 for r in records if r[k].strip())}/{len(records)}")

with open(OUT_JSON, "w") as f:
    json.dump(records, f, indent=1, ensure_ascii=False)

stats = {
    "total": len(records),
    "empty_title": len(empty_title),
    "empty_id": len(empty_id),
    "dup_titles_in_lpm": len(dup_in_lpm),
    "dup_title_extra_rows": sum(n - 1 for n in dup_in_lpm.values()),
    "dup_ids_in_lpm": len(dup_ids),
    "exact_overlap": len(exact),
    "ci_only_overlap": len(ci_only),
    "new_titles": len(new),
    "categories": dict(collections.Counter(r["category"] for r in records)),
    "priorities": dict(collections.Counter(r["priority"] for r in records)),
    "lpm_sources": dict(collections.Counter(r["lpm_source"] for r in records)),
    "id_first": records[0]["id"],
    "id_last": records[-1]["id"],
    "dec1_count": len(dec1),
}
with open(os.path.join(TMP, "overlap_stats.json"), "w") as f:
    json.dump(stats, f, indent=1)
print(json.dumps(stats, indent=1))
