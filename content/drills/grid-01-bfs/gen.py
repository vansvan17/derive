import random
INF = float('inf')
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    R,C=(r.randint(1,4),r.randint(1,4)) if s=='s' else (1000,1000)
    p=r.choice([.2,.5,.8]); gr=[''.join('#' if r.random()<p else '.' for _ in range(C)) for _ in range(R)]
    return f'{R} {C}\n'+'\n'.join(gr)+'\n'
def brute(t):
    q=t.split(); R,C=int(q[0]),int(q[1]); a=q[2:]
    d=[[INF]*C for _ in range(R)]; d[0][0]=int(a[0][0]=='#')
    for _ in range(R*C):
        for i in range(R):
            for j in range(C):
                for x,y in((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=x<R and 0<=y<C: d[i][j]=min(d[i][j],d[x][y]+(a[i][j]=='#'))
    return str(d[-1][-1])
def tests():
    rng = random.Random(133)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['3 4\n.#..\n.##.\n##..\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
