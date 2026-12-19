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
def N(r,size,big,small=7): return r.randint(1,small) if size=='s' else big
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=N(r,s,100000); m=r.randint(0,12) if s=='s' else 200000
    e=graph(r,n,m,(0,9) if s=='s' else (0,10**9),True)
    if s=='b' and r.random()<.5: e=[(i,i+1,10**9) for i in range(1,n)]+e[:m-n+1]
    return lines((n,len(e)),e)
def brute(t):
    it=toks(t); n,m=next(it),next(it); e=[(next(it),next(it),next(it)) for _ in range(m)]
    d=[INF]*(n+1); d[1]=0
    for _ in range(n):
        for u,v,w in e: d[v]=min(d[v],d[u]+w)
    return ' '.join(str(x) if x<INF else '-1' for x in d[1:])
def tests():
    rng = random.Random(130)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['5 5\n1 2 4\n1 3 1\n3 2 2\n2 4 5\n5 1 1\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
