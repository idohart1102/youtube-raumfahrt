import json,sys,collections,datetime as dt,os
B="/Users/admin/orca/workspaces/8. niche Raumfahrt/"
eps={"E001":B+"leatherjacket/episodes/E001_apollo8-weihnachten","E002":B+"pollock/episodes/E002_starfish-prime-1962","E003":B+"wahoo/episodes/E003_hubble-spiegel","E004":B+"tuna/episodes/E004_skylab4-weihnachten","E005":B+"leatherjacket/episodes/E005_apollo11-landung"}
for e,p in eps.items():
    rows=[json.loads(l) for l in open(p+"/qa/gates.jsonl") if l.strip()]
    ts=sorted(r["ts"] for r in rows)
    print(f"\n##### {e} gates={len(rows)} {ts[0]} -> {ts[-1]}")
    g=collections.OrderedDict()
    for r in rows:
        k=r["gate"]
        if k.startswith("qc-chapter") or k.startswith("chapter"): k=k  
        g.setdefault(k,[]).append(r)
    for k,v in g.items():
        fails=sum(1 for r in v if r["verdict"]!="ĐẠT")
        sc=[r.get("score") for r in v if r.get("score") is not None]
        print(f"  {k:28s} n={len(v):3d} fail={fails:3d} scores={sc[:3]}..{sc[-2:]} by={sorted(set(r.get('by','') for r in v))[:3]} {v[0]['ts'][5:16]}->{v[-1]['ts'][5:16]}")
    try:
        runs=[json.loads(l) for l in open(p+"/qa/gemini_runs.jsonl") if l.strip()]
        c=collections.Counter(); s=collections.Counter(); bad=0
        for r in runs: c[r["role"]]+=1; s[r["role"]]+=r.get("secs") or 0; bad+= (not r.get("ok",True))
        print("  gemini:",dict(c)," secs total=%.0f fails=%d"%(sum(s.values()),bad))
    except Exception as ex: print(ex)
