import json,sys,collections,os
W="/Users/admin/orca/workspaces/8. niche Raumfahrt"; M="/Users/admin/IDOHART UNIVERSE/projects/youtube/8. niche Raumfahrt"
eps={"E001":M+"/episodes/E001_apollo8-weihnachten","E002":W+"/pollock/episodes/E002_starfish-prime-1962","E003":W+"/wahoo/episodes/E003_hubble-spiegel","E004":W+"/tuna/episodes/E004_skylab4-weihnachten","E005":W+"/leatherjacket/episodes/E005_apollo11-landung"}
for e,d in eps.items():
    c=collections.defaultdict(lambda:[0,0,[]])
    try: lines=open(d+"/qa/gates.jsonl").read().splitlines()
    except Exception as x: print(e,x); continue
    for l in lines:
        try:r=json.loads(l)
        except: continue
        k=(r.get("gate"),r.get("by"))
        c[k][0]+=1
        if r.get("verdict")!="ĐẠT": c[k][1]+=1
        if r.get("score") is not None: c[k][2].append(r["score"])
    print("==",e)
    for k,v in sorted(c.items(),key=lambda x:str(x)):
        sc=v[2]; print(f"  {k[0]:<20} {str(k[1])[:24]:<24} luot {v[0]:>3} truot {v[1]:>3}  diem {sc[:8]}{'...' if len(sc)>8 else ''}")
    g=collections.Counter()
    try:
        for l in open(d+"/qa/gemini_runs.jsonl"):
            r=json.loads(l); g[(r.get("role"),r.get("model"),r.get("ok"))]+=1
    except Exception as x: print(x)
    print("  gemini:",dict(g))
