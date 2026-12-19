import random
def fmt(a, qs): return '%d %d\n%s\n%s\n' % (len(a), len(qs), ' '.join(map(str, a)), '\n'.join(map(str, qs)))
def small(rng):
    a = [rng.randint(1, 30) for _ in range(rng.randint(1, 8))]
    return fmt(a, [rng.randint(1, 35) for _ in range(rng.randint(1, 6))])
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]; out = []
    for d in t[2 + n:2 + n + q]:
        s = [x for x in a if x % d == 0]                      # test every crate for every question
        out.append('%d %d' % (len(s), sum(s)))
    return '\n'.join(out)
def tests():
    rng = random.Random(10); M = 10**6; out = []
    out.append(fmt([6, 6, 4, 9, M], [1, 2, 3, 7]))                    # the sample
    out.append(fmt([1], [1]))                                         # smallest
    out.append(fmt([1], [2, 1]))
    out.append(fmt([M], [1, M, 2, 3, 500000, 999999]))                # label M, step M
    out.append(fmt([12, 12, 12, 12], [12, 6, 24, 5, 1]))              # all equal: duplicates must add up
    out.append(fmt([5, 5, 10, 10, 15], [5, 10, 15, 20, 1]))          # label d itself is a multiple of d
    out.append(fmt([M] * 3000, [1, M, 2]))                            # 3000 * 10^6 passes 2^31
    for _ in range(3): out.append(small(rng))
    out.append(fmt([M - rng.randint(0, 5) for _ in range(150000)], [1, 2, 5, M, M - 1, M - 2]))   # total about 1.5 * 10^11
    out.append(fmt([rng.randint(1, M) for _ in range(50000)], [rng.randint(1, M) for _ in range(30000)]))
    out.append(fmt([rng.choice([720720, 983040, 510510, 2 * 3 * 5 * 7 * 11 * 13 * 17 * 1, 999983]) for _ in range(50000)],
                   [rng.choice([1, 2, 3, 4, 6, 12, 30, 720720, 999983, 77, 1001]) for _ in range(30000)]))
    return out
