import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for g, c in cases: s += '%d %d\n%s\n%s\n' % (len(g), len(g[0]), '\n'.join(g), c)
    return s
def rndcase(rng, n, m, p, dock, L):
    g = [['#' if rng.random() < p else '.' for _ in range(m)] for _ in range(n)]
    for _ in range(dock): g[rng.randrange(n)][rng.randrange(m)] = '!'
    g[rng.randrange(n)][rng.randrange(m)] = 'S'
    return [''.join(r) for r in g], ''.join(rng.choice('UDLR') for _ in range(L))
def small(rng):
    return fmt([rndcase(rng, rng.randint(1, 5), rng.randint(1, 5), rng.choice([0, 0.2, 0.4]), rng.choice([0, 1, 2]), rng.randint(1, 12)) for _ in range(rng.randint(1, 4))])
def brute(text):
    lines = text.split('\n'); t = int(lines[0]); p = 1; res = []
    for _ in range(t):
        n, m = map(int, lines[p].split()); g = lines[p + 1:p + 1 + n]; cmd = lines[p + 1 + n]; p += n + 2
        pos = [(i, j) for i in range(n) for j in range(m) if g[i][j] == 'S'][0]
        stood = {pos}; stopped = False
        for c in cmd:
            if stopped: break
            dx, dy = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}[c]
            q = ((pos[0] + dx) % n, (pos[1] + dy) % m)
            if g[q[0]][q[1]] == '#': continue
            pos = q; stood.add(pos)
            if g[q[0]][q[1]] == '!': stopped = True
        res.append('%d %d %d' % (pos[0] + 1, pos[1] + 1, len(stood)))
    return '\n'.join(res)
def tests():
    rng = random.Random(1); out = []
    out.append(fmt([(['S.#.', '.#..', '...!'], 'ULDDR'), (['S#.', '...'], 'RDRR')]))   # the sample
    out.append(fmt([(['S'], 'UDLR')]))                            # 1x1: every step wraps onto itself
    out.append(fmt([(['S!'], 'RRRR')]))                           # dock first, the rest must be ignored
    out.append(fmt([(['S..', '...', '...'], 'UULL')]))            # wrap on both axes
    out.append(fmt([(['S.', '.#'], 'RDLU' * 3)]))                 # walks in circles: distinct cells, not moves
    out.append(fmt([(['S#', '..'], 'RRRR')]))                     # refused at once, nothing moves
    out.append(fmt([(['#.#', 'S..', '#.#'], 'LLLL')]))            # wraps right across the edge, furniture beyond it
    out.append(fmt([(['S.....', '......'], 'DDRRRRRRR')]))        # n < m: index x * n + y would collide
    out.append(fmt([(['S.', '..', '..', '..', '..'], 'DDDDDRRR')]))   # n > m
    out.append(fmt([(['S...', '..!.'], 'RRDDD'), (['.S..', '....'], 'DDD'), (['S...'], 'LLLL')]))   # marks must not survive between tests
    for _ in range(3): out.append(small(rng))
    out.append(fmt([rndcase(rng, 400, 500, 0.25, 3, 200000)]))   # one big test
    out.append(fmt([rndcase(rng, rng.randint(1, 6), rng.randint(1, 6), 0.2, rng.choice([0, 1]), rng.randint(1, 20)) for _ in range(9000)]))   # many small tests
    return out
