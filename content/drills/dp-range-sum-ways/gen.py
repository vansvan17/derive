import random
MOD = 10**9 + 7
def fmt(n, a, b, br): return '%d %d %d %d\n%s' % (n, a, b, len(br), (' '.join(map(str, br)) + '\n') if br else '')
def small(rng):
    n = rng.randint(1, 12); a = rng.randint(1, n); b = rng.randint(a, n)
    return fmt(n, a, b, sorted(rng.sample(range(1, n + 1), rng.randint(0, min(n, 4)))))
def brute(text):
    t = text.split(); n, a, b, k = map(int, t[:4]); br = set(map(int, t[4:4 + k]))
    ways = [0] * (n + 1); ways[0] = 1
    for i in range(n + 1):            # push forward from every reachable stone
        if ways[i] == 0: continue
        for d in range(a, b + 1):
            if i + d <= n and (i + d) not in br: ways[i + d] = (ways[i + d] + ways[i]) % MOD
    return str(0 if n in br else ways[n])
def tests():
    rng = random.Random(7); out = []
    out.append(fmt(5, 1, 2, [3]))                                 # the sample
    out.append(fmt(1, 1, 1, []))
    out.append(fmt(1, 1, 1, [1]))                                 # end broken: 0
    out.append(fmt(5, 2, 3, []))                                  # a = 2: stone 1 unreachable
    out.append(fmt(6, 3, 3, []))
    out.append(fmt(7, 3, 3, []))                                  # 0: not a multiple
    out.append(fmt(10, 1, 10, []))                                # b reaches back to stone 0 exactly
    out.append(fmt(10, 4, 10, [5, 6]))
    out.append(fmt(8, 1, 3, [2, 4, 6]))
    for _ in range(4): out.append(small(rng))
    n = 2000000
    out.append(fmt(n, 1, 5, list(range(1999000, 1999060))))                                  # huge counts: modulo and negative remainders
    out.append(fmt(n, 3, 1000, sorted(rng.sample(range(1, n), 50))))
    out.append(fmt(300000, 1, 300000, list(range(299000, 299060))))                        # window as long as n: a slow sum would be n^2
    return out
