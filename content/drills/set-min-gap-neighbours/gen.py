import random
def mk_case(rng, q, maxx, padd):
    cur = set(); lst = []; ops = []
    for _ in range(q):
        if lst and (rng.random() >= padd or len(cur) >= maxx):
            j = rng.randrange(len(lst)); x = lst[j]; lst[j] = lst[-1]; lst.pop(); cur.discard(x); ops.append('- %d' % x)
        else:
            while True:
                x = rng.randint(1, maxx)
                if x not in cur: break
            cur.add(x); lst.append(x); ops.append('+ %d' % x)
    return ops
def fmt(cases): return '%d\n%s' % (len(cases), ''.join('%d\n%s\n' % (len(o), '\n'.join(o)) for o in cases))
def small(rng): return fmt([mk_case(rng, rng.randint(1, 12), rng.randint(3, 12), 0.6) for _ in range(rng.randint(1, 2))])
def brute(text):
    L = text.split('\n'); t = int(L[0]); p = 1; out = []
    for _ in range(t):
        q = int(L[p]); p += 1; cur = []
        for ln in L[p:p + q]:
            o, x = ln.split(); x = int(x)
            if o == '+': cur.append(x)
            else: cur.remove(x)
            s = sorted(cur); out.append(str(min((s[i + 1] - s[i] for i in range(len(s) - 1)), default=-1)))
        p += q
    return '\n'.join(out)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt([['+ 10', '+ 4', '+ 7', '+ 13', '- 7', '- 10', '- 4', '- 13']]))   # the sample
    out.append(fmt([['+ 1000000000', '- 1000000000']]))                               # never two cars
    out.append(fmt([['+ 5', '+ 8', '+ 11', '+ 14', '- 8', '- 11', '- 14']]))          # equal gaps: erase one copy only
    out.append(fmt([['+ 1', '+ 100', '+ 50', '- 50', '+ 2', '- 1']]))                 # cut and re-join a gap; ends
    out.append(fmt([['+ 3', '+ 6', '+ 9', '- 6', '+ 6', '- 3', '- 9']]))
    out.append(fmt([['+ 2', '+ 4', '- 2', '+ 20', '- 4'], ['+ 1', '+ 9', '+ 5'], ['+ 7']]))   # state must not leak between cases
    for _ in range(5): out.append(small(rng))
    out.append(fmt([mk_case(rng, 3000, 40, 0.55) for _ in range(3)]))
    out.append(fmt([mk_case(rng, 3000, 10**9, 0.7) for _ in range(2)]))
    out.append(fmt([mk_case(rng, 60000, 10**9, 0.55)]))
    out.append(fmt([mk_case(rng, 60000, 100000, 0.5)]))                               # many equal gaps
    return out
