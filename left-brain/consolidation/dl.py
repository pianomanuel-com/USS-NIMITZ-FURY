import json, subprocess, sys, os, base64
REPOS=sys.argv[1:]
MAN=json.load(open("/home/hatch/workspace/consolidation/manifest.json"))
def gh(args):
    cmd=["/opt/hatch/bin/github","call-read-tool","--name","get_file_contents","--arguments-json",json.dumps(args)]
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
    return json.loads(r.stdout)
for repo in REPOS:
    outdir=f"/home/hatch/workspace/consolidation/stage/{repo}"
    os.makedirs(outdir,exist_ok=True)
    n=0
    for f in MAN[repo]["files"]:
        if f["size"]>80000:
            open("/home/hatch/workspace/consolidation/skipped.txt","a").write(f"{repo}/{f['path']} ({f['size']}) OVERSIZED\n")
            continue
        try:
            d=gh({"owner":"pianomanuel","repo":repo,"path":f["path"]})
            res=None
            for b in d["result"]["content"]:
                if b.get("type")=="resource" and "resource" in b: res=b["resource"];break
            if not res: continue
            dest=os.path.join(outdir,f["path"])
            os.makedirs(os.path.dirname(dest),exist_ok=True)
            if "text" in res:
                open(dest,"w",encoding="utf-8").write(res["text"]); n+=1
            elif "blob" in res:
                open("/home/hatch/workspace/consolidation/skipped.txt","a").write(f"{repo}/{f['path']} ({f['size']}) BINARY\n")
        except Exception as e: print(f"FAIL {repo}/{f['path']}: {str(e)[:60]}",flush=True)
    print(f"{repo}: {n} files staged",flush=True)
