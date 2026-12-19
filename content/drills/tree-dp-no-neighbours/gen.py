import random
def toks(t): return iter(map(int,t.split()))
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
    n=N(r,s,200000,9); big=9 if s=='s' else 10**9
    return f'{n}\n'+' '.join(str(r.randint(0,big)) for _ in range(n))+'\n'+''.join(f'{u} {v}\n' for u,v in tedges(r,n))
def brute(t):
    it=toks(t); n=next(it); a=[next(it) for _ in range(n)]; e=[(next(it)-1,next(it)-1) for _ in range(n-1)]
    return str(max(sum(a[i] for i in range(n) if m>>i&1) for m in range(1<<n) if not any(m>>u&1 and m>>v&1 for u,v in e)))
def tests():
    rng = random.Random(140)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['5\n4 9 8 1 7\n1 2\n1 3\n3 4\n3 5\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
