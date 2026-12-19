import random
INF = float('inf')
def toks(t): return iter(map(int,t.split()))
def graph(r,n,m,w=None,loops=False):
    e=[]
    for _ in range(m):
        u=r.randint(1,n); v=r.randint(1,n)
        if not loops and n>1:
            while v==u: v=r.randint(1,n)
        elif n==1: continue
        e.append((u,v)+((r.randint(*w),) if w else ()))
    return e
def lines(head,rows): return ' '.join(map(str,head))+'\n'+''.join(' '.join(map(str,x))+'\n' for x in rows)
def rtree(r,n,shape=None):
    shape=shape or r.choice(['rand','path','star','deep'])
    p=[0,0]+[{'rand':lambda i:r.randint(1,i-1),'path':lambda i:i-1,'star':lambda i:1,'deep':lambda i:r.randint(max(1,i-4),i-1)}[shape](i) for i in range(2,n+1)]
    return p
def tedges(r,n,shape=None):
    p=rtree(r,n,shape); lab=list(range(1,n+1)); r.shuffle(lab)
    e=[(lab[i-1],lab[p[i]-1]) if r.random()<.5 else (lab[p[i]-1],lab[i-1]) for i in range(2,n+1)]; r.shuffle(e); return e
def N(r,size,big,small=7): return r.randint(1,small) if size=='s' else big
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=N(r,s,100000,6); m=r.randint(0,9) if s=='s' else 200000
    e=graph(r,n,m,(1,9) if s=='s' else (1,10**9),True)
    if r.random()<.75: e=(e+[x+(r.randint(1,9) if s=='s' else r.randint(1,10**9),) for x in tedges(r,n)])[-200000:]
    return lines((n,len(e)),e)
def brute(t):
    it=toks(t); n,m=next(it),next(it); w=[[INF]*n for _ in range(n)]
    for _ in range(m):
        u,v,c=next(it)-1,next(it)-1,next(it); w[u][v]=min(w[u][v],c); w[v][u]=w[u][v]
    S={0}; tot=0          # Prim, a different algorithm
    while len(S)<n:
        c,v=min(((w[u][v],v) for u in S for v in range(n) if v not in S),default=(INF,0))
        if c==INF: return '-1'
        S.add(v); tot+=c
    return str(tot)
def tests():
    rng = random.Random(134)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['4 5\n1 2 3\n2 3 1\n1 3 2\n3 4 7\n4 4 1\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
