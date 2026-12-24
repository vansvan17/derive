import random
def fmt(rows): return '%d\n%s\n' % (len(rows), '\n'.join(rows))
def rnd(rng, n, p):
    return [''.join('#' if rng.random() < p else '.' for _ in range(n)) for _ in range(n)]
def brute(text):
    import itertools
    t = text.split(); n = int(t[0]); g = t[1:1 + n]; c = 0
    for p in itertools.permutations(range(n)):           # p[r] = column of the queen in row r
        if any(g[r][p[r]] == '#' for r in range(n)): continue
        if len(set(r + p[r] for r in range(n))) < n: continue
        if len(set(r - p[r] for r in range(n))) < n: continue
        c += 1
    return str(c)
def tests():
    rng = random.Random(25); out = []
    out.append(fmt(['.....', '.....', '..#..', '.....', '.....']))                # the sample
    out.append(fmt(['.']))                                          # 1 x 1 free: 1
    out.append(fmt(['#']))                                          # 1 x 1 blocked: 0
    out.append(fmt(['..', '..']))                                   # 2 x 2: 0
    out.append(fmt(['...', '...', '...']))                          # 3 x 3: 0
    out.append(fmt(['....'] * 4))                                   # 2
    out.append(fmt(['.....'] * 5))                                  # 10
    out.append(fmt(['....', '####', '....', '....']))               # a whole row blocked: 0
    out.append(fmt(['.#..', '....', '....', '..#.']))
    out.append(fmt(['......'] * 6))                                 # 4
    for n, p in ((5, 0.2), (6, 0.1), (7, 0.15), (8, 0.05)): out.append(fmt(rnd(rng, n, p)))
    out.append(fmt(['.' * 10] * 10))                                # 724
    out.append(fmt(rnd(rng, 10, 0.03)))
    return out
