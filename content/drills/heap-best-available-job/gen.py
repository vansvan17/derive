import random
def fmt(js): return '%d\n%s\n' % (len(js), '\n'.join('%d %d' % j for j in js))
def small(rng):
    n = rng.randint(1, 7); return fmt([(rng.randint(0, 12), rng.randint(1, 4)) for _ in range(n)])
def brute(text):
    t = list(map(int, text.split())); n = t[0]; js = [(t[1 + 2 * i], t[2 + 2 * i], i) for i in range(n)]
    left = js[:]; now = 0; wait = 0; order = []
    while left:
        av = [j for j in left if j[0] <= now]
        if not av: now = min(j[0] for j in left); continue
        j = min(av, key=lambda j: (j[1], j[2])); left.remove(j); wait += now - j[0]; now += j[1]; order.append(j[2] + 1)
    return '%d\n%s' % (wait, ' '.join(map(str, order)))
def tests():
    rng = random.Random(9); out = []
    out.append(fmt([(0, 5), (1, 9), (2, 2), (3, 1), (20, 4)]))      # the sample
    out.append(fmt([(7, 3)]))                                       # starts late: wait 0
    out.append(fmt([(0, 5), (5, 1), (0, 9)]))                       # job 2 arrives exactly when job 1 ends
    out.append(fmt([(10, 2), (0, 2), (4, 2), (0, 2)]))              # input not sorted by arrival, equal durations
    out.append(fmt([(0, 1), (100, 1), (200, 1), (300, 1)]))         # idle gaps each time
    out.append(fmt([(5, 4), (5, 4), (5, 4)]))                       # all the same: ids decide
    for _ in range(5): out.append(small(rng))
    out.append(fmt([(rng.randint(0, 100), rng.randint(1, 10)) for _ in range(2000)]))
    out.append(fmt([(0, 10**6)] * 50000))                          # now reaches 1e11, wait about 5e15
    out.append(fmt([(rng.randint(0, 10**9), rng.randint(1, 10**6)) for _ in range(50000)]))
    out.append(fmt([(rng.randint(0, 3 * 10**6), rng.randint(1, 60)) for _ in range(30000)]))
    return out
