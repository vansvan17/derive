import random
def toks(t): return iter(map(int,t.split()))
def lines(head,rows): return ' '.join(map(str,head))+'\n'+''.join(' '.join(map(str,x))+'\n' for x in rows)
def rtree(r,n,shape=None):
    shape=shape or r.choice(['rand','path','star','deep'])
    p=[0,0]+[{'rand':lambda i:r.randint(1,i-1),'path':lambda i:i-1,'star':lambda i:1,'deep':lambda i:r.randint(max(1,i-4),i-1)}[shape](i) for i in range(2,n+1)]
    return p
def N(r,size,big,small=7): return r.randint(1,small) if size=='s' else big
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=N(r,s,200000,8); q=r.randint(1,10) if s=='s' else 200000; big=9 if s=='s' else 10**9
    o=[(1,r.randint(1,n),r.randint(-big,big)) if r.random()<.5 else (2,r.randint(1,n)) for _ in range(q-1)]+[(2,r.randint(1,n))]
    return lines((n,q),[rtree(r,n)[2:]]+o)
def brute(t):
    it=toks(t); n,q=next(it),next(it); p=[0,0]+[next(it) for _ in range(n-1)]; a=[0]*(n+1); o=[]
    for _ in range(q):
        if next(it)==1:
            v=next(it); a[v]+=next(it)
        else:
            v=next(it); s=0
            for x in range(1,n+1):
                y=x
                while y and y!=v: y=p[y]
                s+=a[x] if y==v else 0
            o.append(s)
    return '\n'.join(map(str,o))
def tests():
    rng = random.Random(141)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['5 5\n1 1 2 2\n1 4 10\n1 3 5\n2 2\n1 2 -3\n2 1\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
