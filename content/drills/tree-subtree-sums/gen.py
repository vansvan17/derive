import random
from collections import deque
def toks(t): return iter(map(int,t.split()))
def rtree(r,n,shape=None):
    shape=shape or r.choice(['rand','path','star','deep'])
    p=[0,0]+[{'rand':lambda i:r.randint(1,i-1),'path':lambda i:i-1,'star':lambda i:1,'deep':lambda i:r.randint(max(1,i-4),i-1)}[shape](i) for i in range(2,n+1)]
    return p
def tedges(r,n,shape=None):
    p=rtree(r,n,shape); lab=list(range(1,n+1)); r.shuffle(lab)
    e=[(lab[i-1],lab[p[i]-1]) if r.random()<.5 else (lab[p[i]-1],lab[i-1]) for i in range(2,n+1)]; r.shuffle(e); return e
def N(r,size,big,small=7): return r.randint(1,small) if size=='s' else big
def adjof(n,e):
    a=[[] for _ in range(n+1)]
    for u,v in e: a[u].append(v); a[v].append(u)
    return a
def alld(n,e):
    a=adjof(n,e); R=[None]
    for s in range(1,n+1):
        d=[-1]*(n+1); d[s]=0; q=deque([s])
        while q:
            u=q.popleft()
            for v in a[u]:
                if d[v]<0: d[v]=d[u]+1; q.append(v)
        R.append(d)
    return R
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=N(r,s,200000,8); big=9 if s=='s' else 10**9
    e=tedges(r,n); return f'{n}\n'+' '.join(str(r.randint(-big,big)) for _ in range(n))+'\n'+''.join(f'{u} {v}\n' for u,v in e)
def brute(t):
    it=toks(t); n=next(it); a=[0]+[next(it) for _ in range(n)]; d=alld(n,[(next(it),next(it)) for _ in range(n-1)])
    return '\n'.join(f'{d[1][v]} {sum(1 for x in range(1,n+1) if d[1][x]==d[1][v]+d[v][x])} {sum(a[x] for x in range(1,n+1) if d[1][x]==d[1][v]+d[v][x])}' for v in range(1,n+1))
def tests():
    rng = random.Random(138)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['4\n5 -1 2 3\n3 1\n2 3\n1 4\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
