import json, subprocess, sys, os
REPO=sys.argv[1]; KEEPER="uss-nimitz-fury"; OWNER="pianomanuel"; MAXB=30000
STAGE=f"/home/hatch/workspace/consolidation/stage/{REPO}"
def gh(args,timeout=170):
    cmd=["/opt/hatch/bin/github","call-tool","--name","push_files","--arguments-json",json.dumps(args)]
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=timeout)
    return json.loads(r.stdout)
staged=[]
for root,_,files in os.walk(STAGE):
    for fn in files:
        fp=os.path.join(root,fn)
        rel=os.path.relpath(fp,STAGE)
        content=open(fp,encoding="utf-8").read()
        staged.append({"path":f"repos/{REPO}/{rel}","content":content})
print(f"{REPO}: {len(staged)} files from disk",flush=True)
chunks,cur,cb=[],[],0
for s in staged:
    b=len(s["content"].encode("utf-8",errors="replace"))
    if cur and cb+b>MAXB: chunks.append(cur);cur,cb=[],0
    cur.append(s);cb+=b
if cur: chunks.append(cur)
ok=0; shas=[]
for n,ch in enumerate(chunks,1):
    lbl=f" [part {n}/{len(chunks)}]" if len(chunks)>1 else ""
    try:
        r=gh({"owner":OWNER,"repo":KEEPER,"branch":"main","files":ch,
              "message":f"Consolidate {REPO} into keeper (repos/{REPO}/){lbl}"})
        sha=json.loads(r["result"]["content"][0]["text"])["object"]["sha"][:8]
        ok+=1; shas.append(sha); print(f"  chunk {n}/{len(chunks)}: {sha}",flush=True)
    except Exception as e: print(f"  chunk {n} FAILED: {str(e)[:100]}",flush=True)
print(f"DONE {REPO}: {ok}/{len(chunks)}",flush=True)
open(f"/home/hatch/workspace/consolidation/shas-{REPO}.txt","w").write("\n".join(shas))
