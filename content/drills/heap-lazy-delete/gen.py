import random, heapq
def mk(rng, q, maxid, maxv, wadd, wset, wpop):
    present = {}; plist = []; pos = {}; h = []; lines = []
    def drop(i):
        j = pos.pop(i); last = plist.pop()
        if last != i: plist[j] = last; pos[last] = j
    for _ in range(q):
        kind = rng.choices(['add', 'set', 'pop'], [wadd, wset, wpop])[0]
        if kind == 'set' and not plist: kind = 'add'
        if kind == 'add' and len(plist) >= maxid: kind = 'pop'
        if kind == 'add':
            while True:
                i = rng.randint(1, maxid)
                if i not in present: break
            v = rng.randint(0, maxv); present[i] = v; pos[i] = len(plist); plist.append(i); heapq.heappush(h, (v, i))
            lines.append('add %d %d' % (i, v))
        elif kind == 'set':
            i = rng.choice(plist); v = rng.randint(0, maxv); present[i] = v; heapq.heappush(h, (v, i))
            lines.append('set %d %d' % (i, v))
        else:
            while h and present.get(h[0][1]) != h[0][0]: heapq.heappop(h)
            if h:
                v, i = heapq.heappop(h); del present[i]; drop(i)
            lines.append('pop')
    return '%d\n%s\n' % (len(lines), '\n'.join(lines))
def small(rng):
    t = mk(rng, rng.randint(1, 13), 4, 4, 3, 3, 3).split('\n')
    return '%d\n%s\npop\n' % (int(t[0]) + 1, '\n'.join(t[1:-1]))
def brute(text):
    L = text.split('\n'); q = int(L[0]); d = {}; out = []
    for ln in L[1:1 + q]:
        w = ln.split()
        if w[0] == 'pop':
            if not d: out.append('empty')
            else:
                v, i = min((v, i) for i, v in d.items()); out.append('%d %d' % (i, v)); del d[i]
        else: d[int(w[1])] = int(w[2])
    return '\n'.join(out)
def tests():
    rng = random.Random(3); out = []
    out.append('9\nadd 3 50\nadd 1 20\nset 3 10\npop\nadd 2 20\npop\npop\npop\npop\n')   # the sample
    out.append('1\npop\n')                                                       # empty from the start
    out.append('4\nadd 1 5\nset 1 5\npop\npop\n')                               # twin entries, same value
    out.append('6\nadd 1 5\nset 1 9\nset 1 2\npop\npop\npop\n')                 # raise and lower
    out.append('7\nadd 5 0\npop\nadd 5 0\nset 5 0\npop\npop\npop\n')            # id comes back with the same value
    out.append('7\nadd 7 3\nadd 2 3\nadd 9 3\npop\npop\npop\npop\n')            # ties: smaller id first
    for _ in range(5): out.append(small(rng))
    out.append(mk(rng, 2000, 5, 3, 3, 4, 3))
    out.append(mk(rng, 30000, 200000, 10**9, 4, 3, 3))
    out.append(mk(rng, 60000, 300, 10**9, 2, 6, 2))                              # many stale entries
    out.append(mk(rng, 40000, 200000, 10**9, 6, 1, 3))
    return out
