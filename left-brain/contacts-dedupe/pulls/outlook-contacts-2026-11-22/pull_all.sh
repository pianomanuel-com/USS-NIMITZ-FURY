#!/bin/bash
set -u
token=""
page=2
# page-001 already saved; read its token
token=$(python3 -c "import json;print(json.load(open('page-001.json')).get('next_page_token') or '')")
while [ -n "$token" ]; do
  fname=$(printf 'page-%03d.json' "$page")
  /opt/hatch/bin/outlook-contacts list --page-size 100 --page-token "$token" > "$fname"
  rc=$?
  if [ $rc -ne 0 ]; then echo "FAIL page $page rc=$rc"; exit 1; fi
  newtoken=$(python3 -c "import json;d=json.load(open('$fname'));print(d.get('next_page_token') or '');print('count',d.get('count'),'total_people',d.get('total_people'))" )
  echo "page $page: $newtoken"
  token=$(echo "$newtoken" | head -1)
  page=$((page+1))
  if [ $page -gt 100 ]; then echo "safety cap hit"; exit 2; fi
done
echo "DONE last page $((page-1))"
