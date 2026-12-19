import random, itertools, bisect
def fmt(ropes):
    return '%d\n%s' % (len(ropes), ''.join('%d %d\n%s\n' % (L, len(p), ' '.join(map(str, p))) for L, p in ropes))
def small(rng):
    out = []
    for _ in range(rng.randint(1, 3)):
        L = rng.randint(2, 20); n = rng.randint(0, min(5, L - 1))
        out.append((L, rng.sample(range(1, L), n)))
    return fmt(out)
def brute(text):
    lines = text.split('\n'); T = int(lines[0]); res = []
    for r in range(T):
        L, n = map(int, lines[1 + 2 * r].split()); p = list(map(int, lines[2 + 2 * r].split()))
        best = 0 if n == 0 else 10**18
        for perm in itertools.permutations(p):     # every order of cuts, simulated
            pcs = [0, L]; c = 0
            for m in perm:
                k = bisect.bisect(pcs, m); c += pcs[k] - pcs[k - 1]; pcs.insert(k, m)
            best = min(best, c)
        res.append(str(best))
    return '\n'.join(res)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt([(10, [2, 4, 7]), (5, [])]))                   # the sample
    out.append(fmt([(2, [1])]))
    out.append(fmt([(7, [])]))
    out.append(fmt([(10, [7, 2, 4])]))                            # unsorted marks
    out.append(fmt([(9, [1, 2, 3, 4, 5, 6, 7, 8])]))
    out.append(fmt([(100, [50]), (100, [10, 90]), (100, [30, 20, 10])]))
    out.append(fmt([(20, [5, 15]), (6, [1]), (20, [3, 6, 9, 12, 15, 18])]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(10**9, rng.sample(range(1, 10**9), 300)), (10**9, rng.sample(range(1, 10**9), 300))]))
    out.append(fmt([(10**9, list(range(1, 301)))]))
    out.append(fmt([(10**9, [i * 3333333 for i in range(1, 301)]), (10**9, [])] ))
    return out
