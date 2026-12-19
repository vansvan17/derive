import random
def fmt(n, m, s): return '%d %d %d\n' % (n, m, s)
def small(rng): return fmt(rng.randint(1, 7), rng.randint(1, 7), rng.choice([1, rng.randint(1, 50), rng.randint(1, 10**12)]))
def brute(text):
    # a different method: walk with a direction vector and turn at the edge or at a filled cell
    n, m, s = map(int, text.split()); g = [[None] * m for _ in range(n)]
    x = y = 0; dx, dy = 0, 1
    for k in range(n * m):
        g[x][y] = s + k
        nx, ny = x + dx, y + dy
        if not (0 <= nx < n and 0 <= ny < m and g[nx][ny] is None): dx, dy = dy, -dx; nx, ny = x + dx, y + dy
        x, y = nx, ny
    lines = [' '.join(map(str, r)) for r in g]
    diag = []
    for d in range(n + m - 1):
        cells = [(i, d - i) for i in range(n) if 0 <= d - i < m]
        diag += [g[i][j] for i, j in sorted(cells, reverse=True)]
    return '\n'.join(lines + [' '.join(map(str, diag))])
def tests():
    rng = random.Random(1); out = []
    out.append(fmt(3, 4, 1))                                     # the sample
    out.append(fmt(1, 1, 7))
    out.append(fmt(1, 6, 1))                                     # one row: written once only
    out.append(fmt(6, 1, 1))                                     # one column
    out.append(fmt(2, 2, 1))
    out.append(fmt(2, 5, 10))
    out.append(fmt(5, 2, 10))
    out.append(fmt(4, 4, 1))
    out.append(fmt(3, 3, 1))                                     # odd square: single centre cell
    out.append(fmt(3, 5, 10**12))                                # markers beyond int
    for _ in range(3): out.append(small(rng))
    out.append(fmt(1, 1000, 1))
    out.append(fmt(1000, 60, 1))
    out.append(fmt(100, 100, 10**12))
    out.append(fmt(245, 245, 1))
    return out
