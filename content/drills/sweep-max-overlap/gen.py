import random
def fmt(v): return '%d\n%s' % (len(v), ''.join('%d %d\n' % t for t in v))
def small(rng):
    n = rng.randint(1, 7); v = []
    for _ in range(n):
        l = rng.randint(0, 9); v.append((l, l + rng.randint(0, 4)))
    return fmt(v)
def brute(text):
    t = list(map(int, text.split())); n = t[0]
    v = [(t[1 + 2 * i], t[2 + 2 * i]) for i in range(n)]
    return str(max(sum(1 for l, r in v if l <= x <= r) for x in range(0, 20)))
def tests():
    rng = random.Random(5); out = []
    out.append(fmt([(1, 3), (3, 5), (4, 6), (7, 8)]))                # the sample
    out.append(fmt([(0, 0)]))
    out.append(fmt([(1, 3), (3, 5)]))                                # touch at one point: 2
    out.append(fmt([(1, 3), (4, 5)]))                                # adjacent only: 1
    out.append(fmt([(5, 5)] * 4))                                    # identical single points: 4
    out.append(fmt([(1, 10), (2, 9), (3, 8), (4, 7)]))               # nested
    out.append(fmt([(0, 2), (2, 4), (4, 6), (6, 8)]))                # chain of touches: 2
    out.append(fmt([(1, 5), (5, 5), (5, 9)]))                        # three meet at 5
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(0, 10**9)] * 50000))
    v = []
    for _ in range(100000):
        l = rng.randint(0, 10**9); v.append((l, min(10**9, l + rng.randint(0, 3000000))))
    out.append(fmt(v))
    out.append(fmt([(2 * i, 2 * i + 2) for i in range(60000)]))      # every pair touches, answer 2
    return out
