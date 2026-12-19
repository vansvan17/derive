import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for S, a in cases: s += '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
    return s
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 3)):
        n = rng.randint(1, 9); cs.append((rng.randint(1, 12), [rng.randint(-6, 8) for _ in range(n)]))
    return fmt(cs)
def brute(text):
    t = list(map(int, text.split())); p = 1; out = []
    for _ in range(t[0]):
        n, S = t[p], t[p + 1]; a = t[p + 2:p + 2 + n]; p += 2 + n; best = -1
        for L in range(1, n + 1):
            if any(sum(a[i:i + L]) >= S for i in range(n - L + 1)): best = L; break
        out.append(str(best))
    return '\n'.join(out)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt([(7, [1, -2, 4, 3, -1, 2]), (10, [1, 2, 3])]))     # the sample
    out.append(fmt([(5, [5])]))                                       # a single day from the start: needs P[0]
    out.append(fmt([(5, [4]), (1, [-1])]))
    out.append(fmt([(3, [-5, -5, -5]), (1, [0, 0, 0])]))              # no run reaches S
    out.append(fmt([(6, [3, -9, 1, 1, 1, 1, 1, 1])]))                 # an old low start must not block (needs the back pops)
    out.append(fmt([(4, [1, 1, 1, 1, 10, -8, 3])]))                   # several starts become good at the same j
    out.append(fmt([(10, [-4, 8, -1, 2, 5, -3, 9]), (2, [-1, -1, 3, -2, 5])]))
    out.append(fmt([(100, [-50, 120]), (5, [6]), (6, [5]), (3, [2, 1])]))   # several stalls: state must be reset
    out.append(fmt([(9, [rng.randint(-5, 6) for _ in range(30)]) for _ in range(3)]))
    for _ in range(3): out.append(small(rng))
    n = 100000
    out.append(fmt([(10**14, [10**9] * n)]))                          # P reaches 10^14, answer n
    out.append(fmt([(10**12, [rng.randint(-10**9, 10**9) for _ in range(n)])]))
    out.append(fmt([(3 * 10**9, [10**9 if i % 2 == 0 else -10**9 + 1 for i in range(n)])]))   # up and down
    out.append(fmt([(rng.randint(1, 15), [rng.randint(-6, 8) for _ in range(rng.randint(1, 12))]) for _ in range(3000)]))
    return out
