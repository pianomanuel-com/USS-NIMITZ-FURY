import json, subprocess, sys
REPO=sys.argv[1]; KEEPER="uss-nimitz-fury"; OWNER="pianomanuel"; MAXB=30000
def gh(tool,args,write=False,timeout=170):
    cmd=["/opt/hatch/bin/github","call-tool" if write else "call-read-tool",
         "--name",tool,"--arguments-json",json.dumps(args)]
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=timeout)
    return json.loads(r.stdout)
manifest=json.load(open("/home/hatch/workspace/consolidation/manifest.json"))
files=manifest[REPO]["files"]
staged=[]; skipped=0
for i,f in enumerate(files):
    try:
        d=gh("get_file_contents",{"owner":OWNER,"repo":REPO,"path":f["path"]})
        res=None
        for b in d["result"]["content"]:
            if b.get("type")=="resource" and "resource" in b: res=b["resource"]; break
        if not res: continue
        dest=f"repos/{REPO}/{f['path']}"
        if "text" in res:
            if f["size"] > 80000:
                print(f"  SKIP-OVERSIZED {src_path} ({f['size']} bytes)",flush=True)
                open("/home/hatch/workspace/consolidation/skipped.txt","a").write(f"{REPO}/{src_path} ({f['size']} bytes) OVERSIZED\n")
            else:
                staged.append({"path":dest,"content":res["text"]})
        elif "blob" in res:
            skipped+=1
            open("/home/hatch/workspace/consolidation/skipped.txt","a").write(f"{REPO}/{f['path']} ({f['size']})\n")
    except Exception as e: print(f"  FAIL {f['path']}: {str(e)[:80]}",flush=True)
print(f"{REPO}: {len(staged)} text, {skipped} bin skipped",flush=True)
chunks,cur,cb=[],[],0
for s in staged:
    b=len(s["content"].encode("utf-8",errors="replace"))
    if cur and cb+b>MAXB: chunks.append(cur);cur,cb=[],0
    cur.append(s);cb+=b
if cur: chunks.append(cur)
ok=0
for n,ch in enumerate(chunks,1):
    lbl=f" [part {n}/{len(chunks)}]" if len(chunks)>1 else ""
    try:
        r=gh("push_files",{"owner":OWNER,"repo":KEEPER,"branch":"main","files":ch,
            "message":f"Consolidate {REPO} into keeper (repos/{REPO}/){lbl}"},write=True)
        sha=json.loads(r["result"]["content"][0]["text"])["object"]["sha"][:8]
        ok+=1
        print(f"  chunk {n}/{len(chunks)}: {sha}",flush=True)
    except Exception as e: print(f"  chunk {n} FAILED: {str(e)[:100]}",flush=True)
print(f"DONE {REPO}: {ok}/{len(chunks)}",flush=True)
