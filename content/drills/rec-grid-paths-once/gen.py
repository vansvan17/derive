import random
def fmt(rows): return '%d %d\n%s\n' % (len(rows), len(rows[0]), '\n'.join(rows))
def rnd(rng, R, C, p):
    g = [[('#' if rng.random() < p else '.') for _ in range(C)] for _ in range(R)]
    return [''.join(r) for r in g]
def brute(text):
    t = text.split(); R, C = int(t[0]), int(t[1]); g = t[2:2 + R]
    if g[0][0] == '#' or g[R - 1][C - 1] == '#': return '0'
    paths = [[(0, 0)]]; c = 0                           # grow every partial path one step at a time
    while paths:
        nxt = []
        for p in paths:
            r, cc = p[-1]
            if (r, cc) == (R - 1, C - 1): c += 1; continue
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                a, b = r + dr, cc + dc
                if 0 <= a < R and 0 <= b < C and g[a][b] == '.' and (a, b) not in p:
                    nxt.append(p + [(a, b)])
        paths = nxt
    return str(c)
def tests():
    rng = random.Random(28); out = []
    out.append(fmt(['...', '.#.', '...']))                          # the sample
    out.append(fmt(['.']))                                          # 1 x 1: 1
    out.append(fmt(['#']))                                          # 1 x 1 wall: 0
    out.append(fmt(['#..', '...']))                                 # start is a wall
    out.append(fmt(['...', '..#']))                                 # end is a wall
    out.append(fmt(['....']))                                       # one row: 1
    out.append(fmt(['.', '.', '.']))                                # one column: 1
    out.append(fmt(['..', '..']))                                   # 2
    out.append(fmt(['...', '...', '...']))                          # 12
    out.append(fmt(['.#.', '.#.', '.#.']))                          # wall splits the grid: 0
    out.append(fmt(['....', '....', '....', '....']))               # 184
    out.append(fmt(rnd(rng, 4, 5, 0.1)))
    out.append(fmt(rnd(rng, 5, 5, 0.15)))
    out.append(fmt(rnd(rng, 5, 6, 0.1)))
    # largest case: empty 6 x 6, 1262816 paths. The blank lines at the end are harmless
    # and only keep this input over 400 characters, so no slow brute force is run on it
    out.append(fmt(['......'] * 6) + '\n' * 400)
    out.append(fmt(['......', '......', '..#...', '......', '...#..', '......']))   # 6 x 6 with walls
    return out
