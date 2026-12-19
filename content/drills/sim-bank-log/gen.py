import random
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    n=r.randint(1,9) if s=='s' else 100000; W=['ann','bob','cy','dee'] if s=='s' else [''.join(r.choice('abcdef') for _ in range(5)) for _ in range(3000)]; top=20 if s=='s' else 10**9; o=[]
    for i in range(n):
        k=r.random(); a=r.choice(W); c=r.randint(1,top)
        o.append(f'DEPOSIT {a} {c}' if k<.4 else f'SEND {a} {c} '+' '.join(r.choice(W) for _ in range(r.randint(1,4))) if k<.75 else 'UNDO' if k<.88 else f'BALANCE {a}')
    o[-1]='BALANCE '+r.choice(W); return f'{n}\n'+'\n'.join(o)+'\n'
def brute(t):
    from collections import Counter
    L=t.split('\n'); hist=[Counter()]; o=[]
    for l in L[1:int(L[0])+1]:
        q=l.split(); cur=hist[-1]
        if q[0]=='DEPOSIT': c=Counter(cur); c[q[1]]+=int(q[2]); hist.append(c)
        elif q[0]=='SEND':
            x=int(q[2]); to=q[3:]
            if cur[q[1]]<x*len(to): o.append('REFUSED'); continue
            c=Counter(cur); c[q[1]]-=x*len(to)
            for y in to: c[y]+=x
            hist.append(c)
        elif q[0]=='UNDO':
            if len(hist)==1: o.append('NOTHING')
            else: hist.pop()
        else: o.append(str(cur[q[1]]))
    return '\n'.join(o)
def tests():
    rng = random.Random(145)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['8\nDEPOSIT ann 10\nSEND ann 4 bob cy bob\nSEND ann 3 bob cy bob\nBALANCE bob\nUNDO\nBALANCE ann\nUNDO\nBALANCE ann\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
