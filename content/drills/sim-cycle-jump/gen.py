import random
def fmt(m, b, x0, k): return '%d %d %d %d\n' % (m, b, x0, k)
def mu_len(m, b, x0):
    seen = {}; x = x0; t = 0
    while x not in seen: seen[x] = t; x = (x * x + b) % m; t += 1
    return seen[x], t - seen[x]
def small(rng):
    m = rng.randint(1, 30)
    return fmt(m, rng.randrange(m), rng.randrange(m), rng.choice([rng.randint(0, 40), rng.randint(0, 10**18)]))
def brute(text):
    # a different method: Floyd's tortoise and hare finds mu and the cycle length
    m, b, x0, k = map(int, text.split()); f = lambda x: (x * x + b) % m
    tor, har = f(x0), f(f(x0))
    while tor != har: tor, har = f(tor), f(f(har))
    mu = 0; tor = x0
    while tor != har: tor, har = f(tor), f(har); mu += 1
    lam = 1; har = f(tor)
    while tor != har: har = f(har); lam += 1
    steps = k if k < mu else mu + (k - mu) % lam
    x = x0
    for _ in range(steps): x = f(x)
    return str(x)
def find(rng, m, want_tail, want_cycle, tries=4000):
    best = None
    for _ in range(tries):
        b, x0 = rng.randrange(m), rng.randrange(m); mu, ln = mu_len(m, b, x0)
        if mu >= want_tail and ln >= want_cycle: return b, x0, mu, ln
        if best is None or mu * ln > best[2] * best[3]: best = (b, x0, mu, ln)
    return best
def tests():
    rng = random.Random(1); out = []
    out.append(fmt(10, 3, 1, 10**18))                            # the sample
    out.append(fmt(1, 0, 0, 10**18))                             # m = 1: everything is 0
    out.append(fmt(7, 2, 3, 0))                                  # k = 0: the start itself
    out.append(fmt(10, 3, 1, 1))                                 # k inside the tail
    out.append(fmt(10, 3, 1, 2))
    out.append(fmt(10, 3, 1, 3))
    out.append(fmt(5, 0, 0, 10**18 - 1))                         # fixed point
    for _ in range(3): out.append(small(rng))
    b, x0, mu, ln = find(rng, 3000, 12, 12, 30000)
    out.append(fmt(3000, b, x0, mu + 5))                         # just inside the cycle
    out.append(fmt(3000, b, x0, 10**18))
    out.append(fmt(3000, b, x0, mu - 1))                         # last tail step
    out.append(fmt(3000, b, x0, mu + ln))                        # exactly the first time the start of the cycle repeats
    out.append(fmt(524288, 0, 2, 3))                             # long tail (6), cycle of length 1: k - mu is far below -len
    out.append(fmt(524288, 0, 3, 5))
    out.append(fmt(524288, 0, 3, 10**18))
    b, x0, mu, ln = find(rng, 999983, 800, 800, 60)
    out.append(fmt(999983, b, x0, 10**18 - 7))
    out.append(fmt(999983, b, x0, mu + 3 * ln + 1))
    out.append(fmt(999983, b, x0, mu // 2))                      # k inside a long tail
    return out
