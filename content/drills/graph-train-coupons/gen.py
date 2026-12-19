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
    n=N(r,s,50000,6); k=r.randint(0,3) if s=='s' else 5
    e=graph(r,n,r.randint(0,10) if s=='s' else 100000,(0,12) if s=='s' else (1,10**9),True)
    if s=='b': e=[x+(r.randint(1,10**9),) for x in tedges(r,n)]+e[:50001]
    return lines((n,len(e),k),e)
def brute(t):
    it=toks(t); n,m,k=next(it),next(it),next(it); e=[(next(it),next(it),next(it)) for _ in range(m)]
    e+=[(v,u,w) for u,v,w in e]; d=[[INF]*(k+1) for _ in range(n+1)]; d[1][0]=0
    for _ in range(n*(k+1)):
        for u,v,w in e:
            for j in range(k+1):
                d[v][j]=min(d[v][j],d[u][j]+w)
                if j<k: d[v][j+1]=min(d[v][j+1],d[u][j]+w//2)
    a=min(d[n]); return str(a if a<INF else -1)
def tests():
    rng = random.Random(137)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['4 4 1\n1 2 10\n2 4 10\n1 3 3\n3 4 19\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
