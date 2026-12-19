import random
def mk(rng, q, maxv, wadd, wdel, wask):
    lines = []
    for _ in range(q):
        k = rng.choices(['add', 'del', 'ask'], [wadd, wdel, wask])[0]
        lines.append('ask' if k == 'ask' else '%s %d' % (k, rng.randint(1, maxv)))
    return '%d\n%s\n' % (q, '\n'.join(lines))
def small(rng):
    t = mk(rng, rng.randint(1, 13), 3, 3, 3, 2).split('\n')
    return '%d\n%s\nask\n' % (int(t[0]) + 1, '\n'.join(t[1:-1]))
def brute(text):
    L = text.split('\n'); q = int(L[0]); a = []; out = []
    for ln in L[1:1 + q]:
        w = ln.split()
        if w[0] == 'add': a.append(int(w[1]))
        elif w[0] == 'del':
            if int(w[1]) in a: a.remove(int(w[1]))
        else: out.append('empty' if not a else '%d %d' % (min(a), max(a)))
    return '\n'.join(out)
def tests():
    rng = random.Random(4); out = []
    out.append('8\nadd 5\nadd 2\nadd 5\ndel 5\ndel 2\nask\ndel 7\nask\n')          # the sample
    out.append('1\nask\n')                                                      # empty at once
    out.append('5\nadd 4\ndel 4\nask\ndel 4\nask\n')                            # empties, then delete from empty
    out.append('7\nadd 3\nadd 3\nadd 3\ndel 3\nask\ndel 3\nask\n')              # copies of the only value
    out.append('6\nadd 9\nadd 1\ndel 5\nask\ndel 9\nask\n')                     # delete a value that is not there
    out.append('5\nadd 1000000000\nadd 1\ndel 1\nask\ndel 1000000000\n')
    for _ in range(5): out.append(small(rng))
    out.append(mk(rng, 3000, 4, 4, 4, 2))
    out.append(mk(rng, 100000, 5, 4, 4, 3))                                     # many equal values
    out.append(mk(rng, 100000, 10**9, 5, 2, 3))
    return out
