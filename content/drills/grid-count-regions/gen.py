import random
def fmt(g): return '%d %d\n%s\n' % (len(g), len(g[0]), '\n'.join(g))
def rnd(rng, n, m, p): return [''.join('#' if rng.random() < p else '.' for _ in range(m)) for _ in range(n)]
def small(rng): return fmt(rnd(rng, rng.randint(1, 6), rng.randint(1, 6), rng.choice([0.3, 0.5, 0.7])))
def brute(text):
    # a different method: union-find over land cells
    t = text.split(); n, m = int(t[0]), int(t[1]); g = t[2:2 + n]; par = {}
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for i in range(n):
        for j in range(m):
            if g[i][j] == '#': par[(i, j)] = (i, j)
    for (i, j) in list(par):
        for nb in ((i + 1, j), (i, j + 1)):
            if nb in par: par[f(nb)] = f((i, j))
    return str(len({f(a) for a in par}))
def snake(n, m):
    g = []
    for i in range(n):
        if i % 2 == 0: g.append('#' * m)
        elif i % 4 == 1: g.append('.' * (m - 1) + '#')
        else: g.append('#' + '.' * (m - 1))
    return g
def tests():
    rng = random.Random(1); out = []
    out.append(fmt(['##..#', '#...#', '..#..', '#...#']))       # the sample
    out.append(fmt(['#']))
    out.append(fmt(['.']))
    out.append(fmt(['#' * 4] * 3))                               # one island
    out.append(fmt(['.' * 4] * 3))                               # none
    out.append(fmt(['#.#.#.#', '.#.#.#.', '#.#.#.#']))           # touching at corners only: 8 neighbours would say 1
    out.append(fmt(['#.#.#.#.#']))                               # n = 1
    out.append(fmt(['#', '.', '#', '#', '.', '#', '.']))         # m = 1, tall
    out.append(fmt(['#######', '#.....#', '#.###.#', '#.#.#.#', '#.###.#', '#.....#', '#######']))   # ring with a hole
    for _ in range(3): out.append(small(rng))
    out.append(fmt(snake(999, 1000)))                            # one island of half a million cells in a long chain
    out.append(fmt(rnd(rng, 1000, 1000, 0.45)))
    out.append(fmt(rnd(rng, 7, 900, 0.5)))
    return out
