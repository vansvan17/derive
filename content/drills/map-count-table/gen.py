import random
def mk(rng, n, maxv, pplus):
    cnt = {}; keys = []; lines = []          # keys may hold stale values, skipped when drawn
    for _ in range(n):
        x = None
        while keys and cnt and x is None:
            j = rng.randrange(len(keys)); c = keys[j]
            if c in cnt: x = c
            else: keys[j] = keys[-1]; keys.pop()
        if x is not None and rng.random() >= pplus:
            cnt[x] -= 1
            if cnt[x] == 0: del cnt[x]
            lines.append('- %d' % x)
        else:
            x = rng.randint(1, maxv)
            if x not in cnt: cnt[x] = 0; keys.append(x)
            cnt[x] += 1; lines.append('+ %d' % x)
    return '%d\n%s\n' % (n, '\n'.join(lines))
def small(rng): return mk(rng, rng.randint(1, 12), 3, 0.6)
def brute(text):
    L = text.split('\n'); n = int(L[0]); a = []; out = []
    for ln in L[1:1 + n]:
        o, x = ln.split(); x = int(x)
        if o == '+': a.append(x)
        else: a.remove(x)
        out.append(str(len(set(a))))
    return '\n'.join(out)
def tests():
    rng = random.Random(6); out = []
    out.append('7\n+ 4\n+ 4\n+ 9\n- 4\n- 4\n+ 4\n- 9\n')            # the sample
    out.append('2\n+ 1000000000\n- 1000000000\n')                    # back to an empty bag
    out.append('6\n+ 2\n+ 2\n+ 2\n- 2\n- 2\n- 2\n')                   # one value, count 3 down to 0
    out.append('5\n+ 1\n+ 1\n- 1\n+ 2\n- 1\n')                        # remove one of two copies: must stay
    for _ in range(6): out.append(small(rng))
    out.append(mk(rng, 3000, 5, 0.55))
    out.append(mk(rng, 120000, 50000, 0.55))
    out.append(mk(rng, 120000, 30, 0.5))
    return out
