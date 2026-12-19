import random
from collections import deque
def fmt(cases):
    s = '%d\n' % len(cases)
    for g in cases: s += '%d %d\n%s\n' % (len(g), len(g[0]), '\n'.join(g))
    return s
def rndcase(rng, n, m, p, na, nh):
    g = [['#' if rng.random() < p else '.' for _ in range(m)] for _ in range(n)]
    na = min(na, n * m - 1); nh = min(nh, n * m - na)
    cells = rng.sample(range(n * m), min(n * m, na + nh))
    for k, c in enumerate(cells): g[c // m][c % m] = 'A' if k < na else 'H'
    return [''.join(r) for r in g]
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 3)):
        n, m = rng.randint(1, 5), rng.randint(1, 5)
        if n * m < 2: n = 2
        cs.append(rndcase(rng, n, m, rng.choice([0, 0.2, 0.4]), rng.randint(1, 2), rng.randint(1, 2)))
    return fmt(cs)
def brute(text):
    # a different method: one separate search per station, then the minimum per house
    lines = text.split('\n'); t = int(lines[0]); p = 1; res = []
    for _ in range(t):
        n, m = map(int, lines[p].split()); g = lines[p + 1:p + 1 + n]; p += n + 1
        best = {}
        for i in range(n):
            for j in range(m):
                if g[i][j] != 'A': continue
                d = {(i, j): 0}; dq = deque([(i, j)])
                while dq:
                    x, y = dq.popleft()
                    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u, v = x + a, y + b
                        if 0 <= u < n and 0 <= v < m and g[u][v] != '#' and (u, v) not in d: d[(u, v)] = d[(x, y)] + 1; dq.append((u, v))
                for c, k in d.items():
                    if c not in best or k < best[c]: best[c] = k
        houses = [(i, j) for i in range(n) for j in range(m) if g[i][j] == 'H']
        res.append('-1' if any(h not in best for h in houses) else str(max(best[h] for h in houses)))
    return '\n'.join(res)
def tests():
    rng = random.Random(1); out = []
    out.append(fmt([['A..H', '.#..', 'H..A'], ['AH#H.']]))        # the sample
    out.append(fmt([['AH']]))
    out.append(fmt([['A.H']]))
    out.append(fmt([['A#H']]))                                   # unreachable: -1
    out.append(fmt([['A.......H', 'H.......A']]))
    out.append(fmt([['A....H', '......', '.....A']]))            # the far road cell is further than any house
    out.append(fmt([['A#...', '.#.H.', '.#...', '...#A']]))      # first station is not the nearest one for the house
    out.append(fmt([['AH.', '...'], ['A#H', '...'], ['H..', '..A']]))   # arrays must not survive between tests
    out.append(fmt([['H....A', '.####.', 'H....A'], ['A....', '.....', '....H']]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt([rndcase(rng, 400, 500, 0.2, 100000, 50)]))  # 100000 stations: one search each is far too slow
    g = [['.'] * 1000 for _ in range(200)]; g[0][0] = 'A'; g[199][999] = 'H'
    out.append(fmt([[''.join(r) for r in g]]))                   # one long way
    out.append(fmt([rndcase(rng, rng.randint(1, 5), rng.randint(2, 5), 0.2, 1, 1) for _ in range(8000)]))   # many tiny tests
    return out
