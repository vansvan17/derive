import random
def fmt(g): return '%d %d\n%s\n' % (len(g), len(g[0]), '\n'.join(g))
def rnd(rng, n, m, p): return [''.join('#' if rng.random() < p else '.' for _ in range(m)) for _ in range(n)]
def small(rng):
    return fmt(rnd(rng, rng.randint(1, 6), rng.randint(1, 6), rng.choice([0.1, 0.3, 0.5])))
def brute(text):
    t = text.split(); n, m = int(t[0]), int(t[1]); cells = {}
    for i in range(n):
        for j in range(m): cells[(i, j)] = t[2 + i][j]
    r = 0
    for (i, j), c in cells.items():
        if c == '.' and any(cells.get((i + a, j + b)) == '#' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): r += 1
    return str(r)
def tests():
    rng = random.Random(1); out = []
    out.append(fmt(['..#.', '....', '#...']))                   # the sample
    out.append(fmt(['.']))                                       # no neighbours at all
    out.append(fmt(['#']))
    out.append(fmt(['.#.', '...', '.#.']))                       # cells with two wall neighbours
    out.append(fmt(['#.#', '...', '#.#']))                       # diagonal-only walls would count for 8 neighbours
    out.append(fmt(['.......', '....#..']))                      # wide: n=2, m=7 (bounds mixed up)
    out.append(fmt(['.', '.', '.', '#', '.', '.', '.']))         # tall: n=7, m=1
    out.append(fmt(['#' * 5] * 3))                               # no floor
    out.append(fmt(['.' * 5] * 3))                               # no wall
    for _ in range(3): out.append(small(rng))
    out.append(fmt(rnd(rng, 1000, 1000, 0.05)))
    out.append(fmt(rnd(rng, 1, 1000, 0.2)))
    out.append(fmt(rnd(rng, 1000, 1, 0.2)))
    return out
