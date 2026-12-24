import random
def fmt(S, a): return '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 10)
    return fmt(rng.randint(-6, 8), [rng.randint(-4, 5) for _ in range(n)])
def brute(text):
    import itertools
    t = list(map(int, text.split())); n, S = t[0], t[1]; a = t[2:2 + n]; c = 0
    for r in range(n + 1):
        for comb in itertools.combinations(range(n), r):
            if sum(a[i] for i in comb) == S: c += 1
    return str(c)
def tests():
    rng = random.Random(21); out = []
    out.append(fmt(5, [2, 3, -1, 4, 1]))                            # the sample
    out.append(fmt(0, [0]))                                         # empty and {0}: 2
    out.append(fmt(0, [5]))                                         # only the empty subset: 1
    out.append(fmt(5, [5]))
    out.append(fmt(7, [5]))                                         # nothing: 0
    out.append(fmt(0, [0, 0, 0, 0, 0]))                             # 32
    out.append(fmt(0, [1, -1, 2, -2, 3, -3]))                       # empty set counts, negatives cancel
    out.append(fmt(-3, [-1, -2, 4, -3, 3]))
    out.append(fmt(3, [1, 1, 1, 1, 1]))                             # equal values are different items: 10
    for _ in range(4): out.append(small(rng))
    out.append(fmt(0, [0] * 22))                                    # 2^22 subsets, answer 4194304
    out.append(fmt(22 * 10**9, [10**9] * 22))                       # sum 2.2*10^10 overflows int
    out.append(fmt(7, [rng.randint(-5, 5) for _ in range(22)]))
    return out
