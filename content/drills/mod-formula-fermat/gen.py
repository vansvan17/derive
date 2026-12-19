import random
P = 10**9 + 7
def fmt(qs): return '%d\n%s\n' % (len(qs), '\n'.join('%d %d %d %d' % q for q in qs))
def small(rng):
    return fmt([tuple(rng.randint(0, 40) for _ in range(4)) for _ in range(rng.randint(1, 5))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for i in range(t[0]):
        x, y, z, w = t[1 + 4 * i:5 + 4 * i]
        d = x * y - z * w
        # search the answer among v = (d + k*P) / 6 for k = 0..5: exact integer, no inverse needed
        for k in range(6):
            if (d + k * P) % 6 == 0: v = ((d + k * P) // 6) % P; break
        out.append(str(v))
    return '\n'.join(out)
def tests():
    rng = random.Random(3); out = []
    out.append(fmt([(10, 3, 4, 6), (7, 7, 1, 1), (0, 0, 5, 6)]))                # the sample
    out.append(fmt([(0, 0, 0, 0), (1, 1, 1, 1), (6, 1, 0, 0), (0, 0, 6, 1)]))   # zero, and exactly -1
    out.append(fmt([(10**18, 10**18, 0, 0), (10**18, 10**18, 10**18, 10**18 - 1), (P, 1, 0, 0)]))  # huge, not reduced
    out.append(fmt([(1, 1, 10**9, 10**9), (3, 5, 2, 10**18), (5, 5, 5, 6)]))    # negative differences
    out.append(fmt([(P - 1, P - 1, P - 1, P - 1), (P, P, P, P), (2 * P + 3, 4, 1, 1)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(rng.randint(0, 10**18), rng.randint(0, 10**18), rng.randint(0, 10**18), rng.randint(0, 10**18)) for _ in range(20000)]))
    out.append(fmt([(rng.randint(0, P), rng.randint(0, P), rng.randint(0, P), rng.randint(0, P)) for _ in range(30000)]))
    return out
