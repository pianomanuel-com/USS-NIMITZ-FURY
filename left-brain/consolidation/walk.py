import json, subprocess, sys
REPOS = sys.argv[1:] or ["revelation-study","TTS","Starship-Poenix-Ascent","css-surrender-backup",
         "starship-agent","pianomanuel","css-surrender-mirror","SQL",
         "pianomanuel.github.io","uss-surrender","phoenix-flare-private",
         "uss-nimitz-fury-site","USS_STARSHIP-NIMITZ-FURY"]
def gh(args):
    cmd = ["/opt/hatch/bin/github","call-read-tool","--name","get_file_contents",
           "--arguments-json", json.dumps(args)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return json.loads(r.stdout)
def list_dir(repo, path):
    d = gh({"owner":"pianomanuel","repo":repo,"path":path,
            "fields":["type","name","path","size","sha"]})
    return json.loads(d["result"]["content"][0]["text"])
manifest = {}
for repo in REPOS:
    files, stack = [], ["/"]
    try:
        while stack:
            p = stack.pop()
            try: entries = list_dir(repo, p)
            except Exception as e:
                print(f"WARN {repo} {p}: {e}", file=sys.stderr); continue
            for e in entries:
                if e["type"]=="dir": stack.append(e["path"])
                elif e["type"]=="file":
                    files.append({"path":e["path"],"size":e.get("size",0)})
    except Exception as e:
        manifest[repo]={"error":str(e),"files":[]}; continue
    total=sum(f["size"] for f in files)
    manifest[repo]={"file_count":len(files),"total_bytes":total,"files":files}
    print(f"{repo}: {len(files)} files, {total} bytes", flush=True)
json.dump(manifest, open("/home/hatch/workspace/consolidation/manifest.json","w"))
