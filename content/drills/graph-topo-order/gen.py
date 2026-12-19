import random
import itertools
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
    n=N(r,s,100000); m=r.randint(0,9) if s=='s' else 200000
    e=graph(r,n,m)
    if r.random()<.75:
        lab=list(range(1,n+1)); r.shuffle(lab); e=[(lab[min(x)-1],lab[max(x)-1]) for x in e]
    return lines((n,len(e)),e)
def brute(t):
    it=toks(t); n,m=next(it),next(it); e=[(next(it),next(it)) for _ in range(m)]
    for p in itertools.permutations(range(1,n+1)):
        pos={x:i for i,x in enumerate(p)}
        if all(pos[u]<pos[v] for u,v in e): return ' '.join(map(str,p))
    return '-1'
def tests():
    rng = random.Random(131)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['4 3\n3 1\n1 4\n2 4\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
