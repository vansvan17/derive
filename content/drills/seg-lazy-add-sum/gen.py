import random
def fmt(a, ops): return '%d %d\n%s\n%s' % (len(a), len(ops), ' '.join(map(str, a)), ''.join(' '.join(map(str, o)) + '\n' for o in ops))
def rop(rng, n, w, vmax):
    l = rng.randint(1, n); r = rng.randint(l, n)
    return (1, l, r, rng.randint(-vmax, vmax)) if rng.random() < w else (2, l, r)
def small(rng):
    n = rng.randint(1, 9); a = [rng.randint(-9, 20) for _ in range(n)]
    ops = [rop(rng, n, .5, 9) for _ in range(rng.randint(1, 14))] + [(2, 1, n)]
    return fmt(a, ops)
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); k = 2 + n; out = []
    for _ in range(q):
        if t[k] == '1':
            for i in range(int(t[k + 1]) - 1, int(t[k + 2])): a[i] += int(t[k + 3])
            k += 4
        else: out.append(str(sum(a[int(t[k + 1]) - 1:int(t[k + 2])]))); k += 3
    return '\n'.join(out)
def tests():
    rng = random.Random(104); out = []
    out.append(fmt([1, 2, 3, 4, 5], [(2, 2, 4), (1, 1, 3, 10), (2, 1, 5), (1, 2, 5, -1), (2, 3, 5)]))   # the sample
    out.append(fmt([5], [(2, 1, 1), (1, 1, 1, -7), (2, 1, 1)]))                              # n = 1
    out.append(fmt([0] * 6, [(1, 1, 6, 5), (1, 1, 6, 7), (2, 3, 3), (2, 1, 6), (2, 2, 5)]))   # two adds wait in the same node
    out.append(fmt([0] * 8, [(1, 1, 8, 3), (2, 2, 3), (1, 1, 4, 2), (2, 1, 1), (2, 4, 5), (2, 1, 8)]))   # query must push
    out.append(fmt([0] * 7, [(1, 2, 6, 4), (1, 3, 4, 1), (2, 1, 7), (2, 3, 3), (2, 6, 7), (1, 1, 7, -4), (2, 1, 7)]))
    out.append(fmt([10**9] * 5, [(1, 1, 5, 10**6)] * 3 + [(2, 1, 5), (2, 2, 4)]))            # over int
    out.append(fmt([0] * 8, [(1, 1, 8, 5), (1, 3, 4, 7), (2, 1, 8), (2, 5, 8)]))               # partial update below a pending add
    out.append(fmt([-3, 8, 1], [(1, 2, 2, 5), (2, 1, 3), (1, 1, 3, -9), (2, 1, 3), (2, 2, 2)]))
    for _ in range(5): out.append(small(rng))
    n = 200000
    a = [rng.randint(0, 99) for _ in range(n)]
    ops = []
    for _ in range(100000):
        if rng.random() < .5: ops.append((1, rng.randint(1, 50), rng.randint(n - 50, n), rng.randint(-99, 99)))
        else: ops.append((2, rng.randint(1, 50), rng.randint(n - 50, n)))
    out.append(fmt(a, ops))                                                                 # naive loops are too slow
    return out
