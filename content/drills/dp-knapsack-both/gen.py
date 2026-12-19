import random, itertools
def fmt(items, W, t): return '%d %d %d\n%s\n' % (len(items), W, t, '\n'.join('%d %d' % x for x in items))
def small(rng):
    n = rng.randint(1, 4); W = rng.randint(1, 20)
    return fmt([(rng.randint(1, 12), rng.randint(1, 30)) for _ in range(n)], W, rng.randint(1, 2))
def brute(text):
    t = text.split(); n, W, ty = int(t[0]), int(t[1]), int(t[2])
    it = [(int(t[3 + 2 * i]), int(t[4 + 2 * i])) for i in range(n)]
    best = 0
    mx = [1 if ty == 1 else W // w for w, v in it]
    for cnt in itertools.product(*[range(m + 1) for m in mx]):
        if sum(c * w for c, (w, v) in zip(cnt, it)) <= W:
            best = max(best, sum(c * v for c, (w, v) in zip(cnt, it)))
    return str(best)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt([(5, 10), (4, 40), (6, 30)], 10, 1))          # the sample
    out.append(fmt([(3, 5)], 2, 1))                              # nothing fits: 0
    out.append(fmt([(4, 7)], 4, 1))                              # item fills the bag exactly (c = w)
    out.append(fmt([(4, 7)], 12, 2))                             # copies: only UP gives 21
    out.append(fmt([(4, 7)], 12, 1))                             # once: 7
    out.append(fmt([(2, 3), (3, 5)], 7, 2))
    out.append(fmt([(10**9, 10**9), (1, 1)], 5, 2))              # heavy item skipped
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(rng.randint(1, 3000), rng.randint(1, 10**9)) for _ in range(200)], 100000, 1))
    out.append(fmt([(rng.randint(1, 3000), rng.randint(1, 10**9)) for _ in range(200)], 100000, 2))
    out.append(fmt([(1, 10**9)] * 200, 100000, 2))               # 10^14: overflows int
    out.append(fmt([(rng.randint(1, 900), 10**9) for _ in range(200)], 100000, 1))
    return out
