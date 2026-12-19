import random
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
def reach(n,e):
    R=[[i==j for j in range(n+1)] for i in range(n+1)]
    for u,v in e: R[u][v]=True
    for k in range(1,n+1):
        for i in range(1,n+1):
            for j in range(1,n+1): R[i][j]|=R[i][k] and R[k][j]
    return R
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=N(r,s,20000); m=r.randint(0,12) if s=='s' else 80000
    e=graph(r,n,m,None,True)
    if s=='b' and r.random()<.5: e=[(i,i+1) for i in range(1,n)]+e[:50]
    return lines((n,len(e)),e)
def brute(t):
    it=toks(t); n,m=next(it),next(it); R=reach(n,[(next(it),next(it)) for _ in range(m)])
    S={frozenset(j for j in range(1,n+1) if R[i][j] and R[j][i]) for i in range(1,n+1)}
    return f'{len(S)} {max(map(len,S))}'
def tests():
    rng = random.Random(135)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['5 5\n1 2\n2 3\n3 1\n3 4\n4 5\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
