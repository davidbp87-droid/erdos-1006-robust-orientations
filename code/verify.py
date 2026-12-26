#!/usr/bin/env python3
"""Independent verifier (stdlib only).
- Recounts robust orientations by brute force over ALL orientations for
  C5..C10 and Petersen, comparing with data/results.csv.
- Checks every witness in the table: correct edge set, acyclic, every
  edge independent (reversal creates no directed cycle), girth as stated.
- Negative controls: tampered witness/count must be rejected."""
import csv, itertools, sys
from collections import deque

def gp(N,k):
    e=set()
    for i in range(N):
        for a,b in [(i,(i+1)%N),(i,i+N),(N+i,N+(i+k)%N)]:
            e.add(tuple(sorted((a,b))))
    return 2*N,sorted(e)
def cycle(N):
    return N,sorted(tuple(sorted((i,(i+1)%N))) for i in range(N))
def heawood():
    e=set(cycle(14)[1])
    for i in range(1,14,2):
        e.add(tuple(sorted((i,(i+5)%14))))
    return 14,sorted(e)
GRAPHS={f"C{i}":cycle(i) for i in range(5,13)}
GRAPHS.update({"Petersen GP5-2":gp(5,2),"GP7-2":gp(7,2),"Heawood":heawood(),
 "Mobius-Kantor GP8-3":gp(8,3),"GP9-2":gp(9,2),
 "Dodecahedron GP10-2":gp(10,2),"Desargues GP10-3":gp(10,3)})

def girth(n,edges):
    adj=[[] for _ in range(n)]
    for u,v in edges: adj[u].append(v); adj[v].append(u)
    best=10**9
    for s in range(n):
        dist=[-1]*n; par=[-1]*n; dist[s]=0; q=deque([s])
        while q:
            x=q.popleft()
            for y in adj[x]:
                if dist[y]==-1: dist[y]=dist[x]+1; par[y]=x; q.append(y)
                elif y!=par[x] and x!=par[y]: best=min(best,dist[x]+dist[y]+1)
    return best

def is_robust(n,edges,arcs):
    if sorted(tuple(sorted(a)) for a in arcs)!=edges: return False
    adj=[[] for _ in range(n)]
    for a,b in arcs: adj[a].append(b)
    # acyclic (Kahn)
    indeg=[0]*n
    for a,b in arcs: indeg[b]+=1
    q=[i for i in range(n) if indeg[i]==0]; seen=0
    while q:
        x=q.pop(); seen+=1
        for y in adj[x]:
            indeg[y]-=1
            if indeg[y]==0: q.append(y)
    if seen<n: return False
    # every arc independent: no alternate directed path a..b
    for a,b in arcs:
        stack=[a]; vis={a}
        while stack:
            x=stack.pop()
            for y in adj[x]:
                if x==a and y==b: continue
                if y==b: return False
                if y not in vis: vis.add(y); stack.append(y)
    return True

def brute_count(n,edges):
    cnt=0
    for mask in range(1<<len(edges)):
        arcs=[(u,v) if not (mask>>i)&1 else (v,u) for i,(u,v) in enumerate(edges)]
        if is_robust(n,edges,arcs): cnt+=1
    return cnt

def main():
    rows=list(csv.DictReader(open("data/results.csv")))
    assert len(rows)==len(GRAPHS), (len(rows),len(GRAPHS))
    for row in rows:
        name=row["graph"]; n,edges=GRAPHS[name]
        assert int(row["vertices"])==n and int(row["edges"])==len(edges)
        assert int(row["girth"])==girth(n,edges), name
        arcs=[tuple(map(int,s.split("->"))) for s in row["witness"].split()]
        assert is_robust(n,edges,arcs), f"witness fails {name}"
        print(f"{name}: witness OK, girth {row['girth']}, robust={row['robust_orientations']}")
    for name in [f"C{i}" for i in range(5,11)]+["Petersen GP5-2"]:
        n,edges=GRAPHS[name]
        c=brute_count(n,edges)
        stated=int(next(r["robust_orientations"] for r in rows if r["graph"]==name))
        assert c==stated, (name,c,stated)
        print(f"{name}: brute-force recount {c} == table")
    # negative controls
    n,edges=GRAPHS["Petersen GP5-2"]
    row=next(r for r in rows if r["graph"]=="Petersen GP5-2")
    arcs=[tuple(map(int,s.split("->"))) for s in row["witness"].split()]
    assert not is_robust(n,edges,arcs[:-1])  # missing edge
    assert not is_robust(n,edges,arcs+[(arcs[0][1],arcs[0][0])])  # extra arc
    # a directed cycle orientation must be rejected
    cyc=[(i,(i+1)%5) for i in range(5)]
    assert not is_robust(5,cycle(5)[1],cyc)
    print("negative controls rejected as required")
    print("ALL CHECKS PASS")
if __name__=="__main__":
    main()
