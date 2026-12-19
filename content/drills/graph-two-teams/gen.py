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
    n=N(r,s,100000); m=r.randint(0,7) if s=='s' else 150000
    e=graph(r,n,m)
    if r.random()<.75:
        c=[r.randint(0,1) for _ in range(n+1)]; e=[x for x in e if c[x[0]]!=c[x[1]]]
    return lines((n,len(e)),e)
def brute(t):
    it=toks(t); n,m=next(it),next(it); e=[(next(it),next(it)) for _ in range(m)]
    for c in itertools.product((1,2),repeat=n):
        if all(c[u-1]!=c[v-1] for u,v in e): return ' '.join(map(str,c))
    return '-1'
def tests():
    rng = random.Random(132)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['5 3\n1 4\n4 2\n5 3\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
