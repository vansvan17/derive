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
def rtree(r,n,shape=None):
    shape=shape or r.choice(['rand','path','star','deep'])
    p=[0,0]+[{'rand':lambda i:r.randint(1,i-1),'path':lambda i:i-1,'star':lambda i:1,'deep':lambda i:r.randint(max(1,i-4),i-1)}[shape](i) for i in range(2,n+1)]
    return p
def tedges(r,n,shape=None):
    p=rtree(r,n,shape); lab=list(range(1,n+1)); r.shuffle(lab)
    e=[(lab[i-1],lab[p[i]-1]) if r.random()<.5 else (lab[p[i]-1],lab[i-1]) for i in range(2,n+1)]; r.shuffle(e); return e
def N(r,size,big,small=7): return r.randint(1,small) if size=='s' else big
def comps(n,e):
    p=list(range(n+1))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for u,v in e: p[f(u)]=f(v)
    return sum(f(i)==i for i in range(1,n+1))
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=N(r,s,20000); e=tedges(r,n)
    if s=='s' and e and r.random()<.3: e.pop()
    e+=graph(r,n,r.randint(0,3) if s=='s' else r.choice([5,6000,60000]))
    r.shuffle(e); return lines((n,len(e)),e)
def brute(t):
    it=toks(t); n,m=next(it),next(it); e=[(next(it),next(it)) for _ in range(m)]; c=comps(n,e)
    a=[i+1 for i in range(m) if comps(n,e[:i]+e[i+1:])>c]
    return ' '.join(map(str,[len(a)]+a))
def tests():
    rng = random.Random(136)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['5 6\n1 2\n2 3\n3 1\n3 4\n4 5\n4 5\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
