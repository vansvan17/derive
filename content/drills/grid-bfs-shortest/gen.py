import random
from collections import deque
def fmt(g): return '%d %d\n%s\n' % (len(g), len(g[0]), '\n'.join(g))
def place(rng, g):
    n, m = len(g), len(g[0]); g = [list(r) for r in g]
    a, b = rng.sample(range(n * m), 2)
    g[a // m][a % m] = 'S'; g[b // m][b % m] = 'T'
    return [''.join(r) for r in g]
def rnd(rng, n, m, p):
    return place(rng, [''.join('#' if rng.random() < p else '.' for _ in range(m)) for _ in range(n)])
def small(rng):
    return fmt(rnd(rng, rng.randint(1, 6), rng.randint(2 if False else 1, 6) if False else rng.randint(2, 6), rng.choice([0.0, 0.2, 0.4])))
def brute(text):
    # a different method: relax distances over and over until nothing improves
    t = text.split(); n, m = int(t[0]), int(t[1]); g = t[2:2 + n]; INF = 10**9
    d = [[INF] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if g[i][j] == 'S': d[i][j] = 0
            if g[i][j] == 'T': T = (i, j)
    ch = True
    while ch:
        ch = False
        for i in range(n):
            for j in range(m):
                if g[i][j] == '#': continue
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    x, y = i + a, j + b
                    if 0 <= x < n and 0 <= y < m and d[x][y] + 1 < d[i][j]: d[i][j] = d[x][y] + 1; ch = True
    return str(d[T[0]][T[1]] if d[T[0]][T[1]] < INF else -1)
def snake(n, m):
    g = []
    for i in range(n):
        if i % 2 == 0: g.append('.' * m)
        elif i % 4 == 1: g.append('#' * (m - 1) + '.')
        else: g.append('.' + '#' * (m - 1))
    g[0] = 'S' + g[0][1:]
    last = list(g[-1]); last[-1 if (n - 1) % 2 == 0 else 0] = 'T'; g[-1] = ''.join(last)
    return g
def tests():
    rng = random.Random(1); out = []
    out.append(fmt(['S.#T', '.##.', '....']))                    # the sample
    out.append(fmt(['ST']))                                      # smallest map, 1 step
    out.append(fmt(['S#T']))                                     # unreachable: -1 (a 0 init prints 0)
    out.append(fmt(['S..', '.#.', '..T']))
    out.append(fmt(['S.....T', '.......']))                      # wide
    out.append(fmt(['S', '.', '.', '.', '.', '.', 'T']))         # tall
    out.append(fmt(['S.#', '.##', '##T']))                       # walled off
    out.append(fmt(['S....', '.###.', '.#T#.', '.#.#.', '.....']))   # path goes around a loop
    for _ in range(4): out.append(small(rng))
    big = [['.'] * 1000 for _ in range(1000)]; big[0][0] = 'S'; big[999][999] = 'T'   # a stack-based search goes wrong here
    out.append(fmt([''.join(r) for r in big]))
    out.append(fmt(snake(999, 1000)))                            # a long winding corridor
    out.append(fmt(rnd(rng, 1000, 1000, 0.3)))
    return out
