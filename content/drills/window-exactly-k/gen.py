import random
def case(a, K): return '%d %d\n%s\n' % (len(a), K, ' '.join(map(str, a)))
def fmt(cases): return '%d\n%s' % (len(cases), ''.join(case(a, K) for a, K in cases))
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 4)):
        n = rng.randint(1, 9); cs.append(([rng.choice([0, 0, 1, 2, 3, 5]) for _ in range(n)], rng.randint(0, 8)))
    return fmt(cs)
def brute(text):
    t = text.split(); p = 1; res = []
    for _ in range(int(t[0])):
        n, K = int(t[p]), int(t[p + 1]); a = list(map(int, t[p + 2:p + 2 + n])); p += 2 + n
        res.append(str(sum(1 for i in range(n) for j in range(i, n) if sum(a[i:j + 1]) == K)))
    return '\n'.join(res)
def tests():
    rng = random.Random(16); n = 200000; out = []
    out.append(fmt([([1, 2, 0, 1, 2], 3), ([0, 5, 0, 0], 0)]))       # the sample
    out.append(fmt([([0], 0)]))                                      # smallest, K = 0
    out.append(fmt([([4], 0)]))                                      # K = 0 and no zero: 0
    out.append(fmt([([4], 4)]))
    out.append(fmt([([3, 3, 3], 5)]))                                # nothing is exactly K
    out.append(fmt([([0, 0, 0, 0, 0], 0)]))                          # all zeros, K = 0: 15
    out.append(fmt([([0, 0, 0, 0, 0], 1)]))
    out.append(fmt([([1, 0, 0, 1, 0, 0, 1], 2)]))                    # zeros at the ends of a good stretch
    out.append(fmt([([2, 0, 3], 0), ([5, 5, 0, 5], 5), ([0, 1, 0], 1)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([([10**9] * 3000, 3 * 10**9)]))                   # the stretch total passes int
    out.append(fmt([([0] * n, 0)]))                                  # 20000100000: needs long long
    out.append(fmt([([rng.choice([0, 0, 0, 1, 2]) for _ in range(n)], 1000)]))
    out.append(fmt([([rng.randint(0, 3) for _ in range(20)], rng.randint(0, 12)) for _ in range(10000)]))
    return out
