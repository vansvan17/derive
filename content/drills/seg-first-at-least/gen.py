import random
def fmt(c, ev): return '%d %d\n%s\n%s' % (len(c), len(ev), ' '.join(map(str, c)), ''.join(' '.join(map(str, e)) + '\n' for e in ev))
def rev(rng, n, xm, ym, w=.7):
    return (1, rng.randint(1, xm)) if rng.random() < w else (2, rng.randint(1, n), rng.randint(1, ym))
def small(rng):
    n = rng.randint(1, 9); c = [rng.randint(0, 10) for _ in range(n)]
    return fmt(c, [rev(rng, n, 10, 6) for _ in range(rng.randint(1, 14))] + [(1, rng.randint(1, 8))])
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); c = list(map(int, t[2:2 + n])); k = 2 + n; out = []
    for _ in range(q):
        if t[k] == '1':
            x = int(t[k + 1]); k += 2; r = 0
            for i in range(n):
                if c[i] >= x: r = i + 1; c[i] -= x; break
            out.append(str(r))
        else: c[int(t[k + 1]) - 1] += int(t[k + 2]); k += 3
    return '\n'.join(out)
def tests():
    rng = random.Random(108); out = []; n = 200000
    out.append(fmt([2, 5, 1, 5], [(1, 5), (1, 4), (1, 3), (2, 3, 4), (1, 3), (1, 6)]))   # the sample
    out.append(fmt([3], [(1, 3), (1, 1), (2, 1, 2), (1, 2), (1, 1)]))                    # n = 1
    out.append(fmt([4, 4, 4, 4], [(1, 4)] * 5))                                          # leftmost among equals
    out.append(fmt([1, 1, 1, 1, 1], [(1, 1)] * 6 + [(1, 2)]))                            # n = 5: padding leaves, then nothing
    out.append(fmt([0, 0, 0], [(1, 1), (2, 3, 5), (1, 5), (1, 1), (2, 2, 1), (1, 1)]))   # beds appear later
    out.append(fmt([1, 9, 3, 9, 2, 9, 1], [(1, 9), (1, 9), (1, 9), (1, 9), (1, 3), (1, 2), (1, 2), (1, 1)]))   # a parent must see the new max
    out.append(fmt([10**9, 10**9, 10**9], [(2, 1, 10**9), (2, 1, 10**9), (2, 1, 10**9), (1, 10**9), (1, 10**9), (1, 10**9), (1, 10**9)]))   # beds over int
    for _ in range(5): out.append(small(rng))
    out.append(fmt([rng.randint(0, 100) for _ in range(1000)], [rev(rng, 1000, 60, 30) for _ in range(1500)]))
    out.append(fmt([1] * (n - 1) + [10**9], [(1, 2)] * 100000 + [(2, 5, 3)] * 5000))     # a linear first-fit scan is too slow
    return out
