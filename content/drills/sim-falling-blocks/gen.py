import random
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    R,C=(r.randint(1,6),r.randint(1,6)) if s=='s' else (60,60); L=r.choice(['AB','ABC','AAAB','ABCDE'])
    return f'{R} {C} {r.randint(2,4) if s=="s" else r.randint(2,6)}\n'+'\n'.join(''.join(r.choice(L+'.') for _ in range(C)) for _ in range(R))+'\n'
def brute(t):
    q=t.split(); R,C,K=map(int,q[:3]); a={(i,j):q[3+i][j] for i in range(R) for j in range(C) if q[3+i][j]!='.'}; rounds=0
    while 1:
        left=set(a); kill=set()
        while left:
            comp={left.pop()}; grow=True
            while grow:
                more={c for c in left if any(abs(c[0]-d[0])+abs(c[1]-d[1])==1 and a[c]==a[d] for d in comp)}
                grow=bool(more); comp|=more; left-=more
            if len(comp)>=K: kill|=comp
        if not kill: break
        rounds+=1; new={}
        for j in range(C):
            col=[a[i,j] for i in range(R-1,-1,-1) if (i,j) in a and (i,j) not in kill]
            for h,x in enumerate(col): new[R-1-h,j]=x
        a=new
    return f'{rounds}\n'+'\n'.join(''.join(a.get((i,j),'.') for j in range(C)) for i in range(R))
def tests():
    rng = random.Random(144)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['4 3 3\nB.A\nAAB\nBAB\nBCC\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
