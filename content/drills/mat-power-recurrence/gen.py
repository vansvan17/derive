import random
P = 10**9 + 7
def toks(t): return iter(map(int,t.split()))
def lines(head,rows): return ' '.join(map(str,head))+'\n'+''.join(' '.join(map(str,x))+'\n' for x in rows)
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    T=r.randint(1,5) if s=='s' else 100; rows=[]
    for _ in range(T):
        k=r.randint(1,4) if s=='s' else 8; n=r.randint(1,25) if s=='s' else r.randint(10**17,10**18); m=9 if s=='s' else P-1
        rows+=[(k,n),[r.randint(0,m) for _ in range(k)],[r.randint(0,m) for _ in range(k)]]
    return lines((T,),rows)
def brute(t):
    it=toks(t); o=[]
    for _ in range(next(it)):
        k,n=next(it),next(it); c=[next(it) for _ in range(k)]; f=[next(it) for _ in range(k)]
        while len(f)<n: f.append(sum(c[j]*f[-1-j] for j in range(k))%P)
        o.append(f[n-1]%P)
    return '\n'.join(map(str,o))
def tests():
    rng = random.Random(143)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['3\n2 10\n1 1\n1 1\n3 2\n1 2 3\n7 8 9\n1 4\n3\n2\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
