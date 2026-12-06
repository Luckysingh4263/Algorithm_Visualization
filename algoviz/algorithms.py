from heapq import heappush,heappop
import math
def C(t,s,c): return {"time":t,"space":s,"comparison":c}
def parse_edges(text):
    out=[]
    for p in text.replace("\n", ",").split(","):
        if p.strip():
            a,b,w=p.split(); out.append((a,b,float(w)))
    return out
def dijkstra_steps(nodes,edges,start):
    g={n:[] for n in nodes}
    for u,v,w in edges:g[u]+=[(v,w)];g[v]+=[(u,w)]
    d={n:math.inf for n in nodes}; d[start]=0;p={n:None for n in nodes};vis=set();q=[(0,start)];S=[]
    def add(a,desc,u=None):S.append({"action":a,"description":desc,"state":{"distances":{k:("∞" if math.isinf(v) else v) for k,v in d.items()},"parents":p.copy(),"visited":sorted(vis),"current":u},"complexity":C("O((V+E) log V)","O(V+E)","Educational state count vs theoretical complexity.")})
    add("Initialize",f"Distance of {start}=0.",start)
    while q:
        du,u=heappop(q)
        if u in vis or du!=d[u]:continue
        vis.add(u);add("Extract minimum",f"Finalize {u} at distance {du}.",u)
        for v,w in g[u]:
            add("Inspect edge",f"Inspect {u} → {v} (weight {w}).",u)
            nd=du+w
            if nd<d[v]:d[v]=nd;p[v]=u;heappush(q,(nd,v));add("Relax","Update "+v+" to "+str(nd),v)
    add("Complete","Shortest paths finalized.");return S
def astar_steps(nodes,edges,start,goal,pos):
    g={n:[] for n in nodes}
    for u,v,w in edges:g[u]+=[(v,w)];g[v]+=[(u,w)]
    def h(a):return math.dist(pos[a],pos[goal])
    gs={n:math.inf for n in nodes};fs={n:math.inf for n in nodes};p={n:None for n in nodes};gs[start]=0;fs[start]=h(start);q=[(fs[start],start)];closed=set();S=[]
    def add(a,d,u=None):S.append({"action":a,"description":d,"state":{"g":gs.copy(),"f":fs.copy(),"parents":p.copy(),"closed":sorted(closed),"current":u},"complexity":C("O(E log V) typical","O(V+E)","Heuristic quality affects practical performance.")})
    add("Initialize",f"Start {start}, goal {goal}.")
    while q:
        _,u=heappop(q)
        if u in closed:continue
        add("Select node",f"Select {u} using f=g+h.",u)
        if u==goal: add("Goal reached",f"Reached {goal}.");break
        closed.add(u)
        for v,w in g[u]:
            if v in closed:continue
            ng=gs[u]+w;add("Inspect edge",f"Check {u} → {v}.",u)
            if ng<gs[v]:p[v]=u;gs[v]=ng;fs[v]=ng+h(v);heappush(q,(fs[v],v));add("Update",f"Update {v}: g={ng:.2f}, f={fs[v]:.2f}.",v)
    return S
class DSU:
    def __init__(s,a):s.p={x:x for x in a};s.r={x:0 for x in a}
    def find(s,x):
        if s.p[x]!=x:s.p[x]=s.find(s.p[x])
        return s.p[x]
    def union(s,a,b):
        a,b=s.find(a),s.find(b)
        if a==b:return False
        if s.r[a]<s.r[b]:a,b=b,a
        s.p[b]=a
        if s.r[a]==s.r[b]:s.r[a]+=1
        return True
def union_find_steps(elems,ops):
    d=DSU(elems);S=[]
    def add(a,x):S.append({"action":a,"description":x,"state":{"parent":d.p.copy(),"rank":d.r.copy()},"complexity":C("O(α(n)) amortized","O(n)","Inverse Ackermann growth is extremely slow.")})
    add("Initialize","Create singleton sets.")
    for o in ops:
        if o[0].lower()=="find": add("Find",f"Find({o[1]}) = {d.find(int(o[1]))}.")
        elif o[0].lower()=="union": add("Union",f"Union({o[1]},{o[2]}) executed: {'merged' if d.union(int(o[1]),int(o[2])) else 'already connected'}.")
    return S
def segment_tree_steps(a,op,l,r):
    n=len(a);t=[None]*(4*n);S=[]
    def comb(x,y):
        if x is None:return y
        if y is None:return x
        return x+y if op=="sum" else min(x,y) if op=="min" else max(x,y)
    def add(act,desc,node,rg):S.append({"action":act,"description":desc,"state":{"array":a,"tree_node":node,"range":rg,"value":t[node]},"complexity":C("O(n) build; O(log n) query","O(n)","Trace counts recursive visualization states.")})
    def build(i,x,y):
        if x==y:t[i]=a[x];add("Build leaf",f"Index {x} = {a[x]}",i,[x,y]);return
        m=(x+y)//2;build(i*2,x,m);build(i*2+1,m+1,y);t[i]=comb(t[i*2],t[i*2+1]);add("Build node",f"Range [{x},{y}] = {t[i]}",i,[x,y])
    def query(i,x,y):
        if r<x or y<l:return None
        if l<=x and y<=r:add("Query hit",f"Range [{x},{y}] contributes {t[i]}",i,[x,y]);return t[i]
        m=(x+y)//2;v=comb(query(i*2,x,m),query(i*2+1,m+1,y));add("Query combine",f"Range [{x},{y}] → {v}",i,[x,y]);return v
    build(1,0,n-1);v=query(1,0,n-1);add("Complete",f"{op} query [{l},{r}] = {v}",1,[0,n-1]);return S
def trie_steps(words):
    root={"children":{},"end":False};S=[]
    def clean(n):return {"children":{k:clean(v) for k,v in n["children"].items()},"end":n["end"]}
    def add(a,d):S.append({"action":a,"description":d,"state":{"trie":clean(root)},"complexity":C("O(L) per word","O(total characters)","Total insertion cost is proportional to stored characters.")})
    add("Initialize","Empty trie.")
    for w in words:
        n=root
        for ch in w:
            if ch not in n["children"]:n["children"][ch]={"children":{},"end":False};add("Create node",f"Create '{ch}' for {w}.")
            else:add("Traverse",f"Follow '{ch}'.")
            n=n["children"][ch]
        n["end"]=True;add("Mark word",f"Mark '{w}' complete.")
    add("Complete","All words inserted.");return S