import random, itertools
def fmt(tabs):
    s = '%d\n' % len(tabs)
    for m, pre in tabs:
        n = len(m)
        s += '%d\n%s\n' % (n, '\n'.join(' '.join(map(str, r)) for r in m))
        for i in range(n): s += '%d%s\n' % (len(pre.get(i, [])), ''.join(' %d' % (v + 1) for v in pre.get(i, [])))
    return s
def rt(rng, n, hi, pneg, pp=0.0):
    m = [[(-1 if rng.random() < pneg else rng.randint(0, hi)) for _ in range(n)] for _ in range(n)]
    pre = {}
    for i in range(n):
        for j in range(n):
            if i != j and rng.random() < pp: pre.setdefault(i, []).append(j)
    return (m, pre)
def small(rng):
    return fmt([rt(rng, rng.randint(1, 6), rng.choice([5, 20]), rng.choice([0, 0.3]), rng.choice([0, 0.15, 0.3])) for _ in range(rng.randint(1, 2))])
def brute(text):
    t = list(map(int, text.split())); T = t[0]; p = 1; res = []
    for _ in range(T):
        n = t[p]; p += 1
        m = [t[p + n * r:p + n * r + n] for r in range(n)]; p += n * n
        pre = {}
        for i in range(n):
            q = t[p]; pre[i] = [x - 1 for x in t[p + 1:p + 1 + q]]; p += 1 + q
        best = -1
        for perm in itertools.permutations(range(n)):     # perm[r] = volunteer on shift r
            pos = {v: r for r, v in enumerate(perm)}
            if all(m[r][perm[r]] >= 0 for r in range(n)) and all(pos[a] < pos[i] for i in range(n) for a in pre[i]):
                v = sum(m[r][perm[r]] for r in range(n))
                if best < 0 or v < best: best = v
        res.append(str(best))
    return '\n'.join(res)
def tests():
    rng = random.Random(9); out = []
    out.append(fmt([([[4, 2, 8], [2, 6, 1], [5, 5, 9]], {1: [0]}), ([[-1, 3], [-1, 4]], {})]))   # the sample
    out.append(fmt([([[0]], {})]))                                # n = 1, cost 0 (answer 0, not -1)
    out.append(fmt([([[-1]], {})]))                               # n = 1 impossible
    out.append(fmt([([[7, 1], [1, 7]], {})]))
    out.append(fmt([([[7, 1], [1, 7]], {0: [1]})]))               # volunteer 2 first forced: 1 + 1 = 2? no: needs 2 on shift 1
    out.append(fmt([([[3, -1, -1], [-1, 3, -1], [-1, -1, 3]], {})]))
    out.append(fmt([([[1, 1, -1], [1, 1, -1], [1, 1, -1]], {})]))  # no perfect assignment although many cells ok
    out.append(fmt([([[5, 0, 0], [0, 5, 0], [0, 0, 5]], {0: [1], 1: [2]})]))   # chain: 3, 2, 1 forced; shift index matters
    out.append(fmt([([[1, 1], [1, 1]], {0: [1], 1: [0]})]))       # trainers form a cycle: -1
    out.append(fmt([rt(rng, 5, 9, 0, 0.1), rt(rng, 2, 9, 0, 0), rt(rng, 4, 9, 0, 0.2)]))      # reset between fairs
    for _ in range(4): out.append(small(rng))
    out.append(fmt([([[10**9] * 18 for _ in range(18)], {})]))    # 1.8 * 10^10 total
    out.append(fmt([rt(rng, 18, 10**9, 0.2, 0.02) for _ in range(2)]))
    out.append(fmt([rt(rng, 18, 10**9, 0.0, 0.05) for _ in range(2)]))
    return out
