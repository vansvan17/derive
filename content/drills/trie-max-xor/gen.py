import random
def lines(head,rows): return ' '.join(map(str,head))+'\n'+''.join(' '.join(map(str,x))+'\n' for x in rows)
# make(rng, size): one input, small (s) or big (b)
def make(r,s):
    q=r.randint(1,10) if s=='s' else 200000; big=15 if s=='s' else 10**9; have=[]; o=[]
    for i in range(q):
        k=r.random()
        if i==q-1: o.append(('?',r.randint(0,big)))
        elif have and k<.25:
            j=r.randrange(len(have)); have[j],have[-1]=have[-1],have[j]; o.append(('-',have.pop()))
        elif k<.7: have.append(r.randint(0,big)); o.append(('+',have[-1]))
        else: o.append(('?',r.randint(0,big)))
    return lines((q,),o)
def brute(t):
    L=t.split('\n'); S=[]; o=[]
    for l in L[1:int(L[0])+1]:
        c,x=l.split(); x=int(x)
        if c=='+': S.append(x)
        elif c=='-': S.remove(x)
        else: o.append(max((x^y for y in S),default=-1))
    return '\n'.join(map(str,o))
def tests():
    rng = random.Random(142)
    small = sorted({make(rng, 's') for _ in range(60)}, key=lambda t: (len(t), t))
    return ['6\n? 5\n+ 3\n+ 8\n? 5\n- 8\n? 5\n'] + small[::max(1, len(small) // 11)] + [make(rng, 'b') for _ in range(3)]
