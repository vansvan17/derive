import random
MOD = 10**9 + 7
def fmt(g): return '%d %d\n%s\n' % (len(g), len(g[0]), '\n'.join(g))
def rnd(rng, R, C, p):
    g = [[('#' if rng.random() < p else '.') for _ in range(C)] for _ in range(R)]
    return [''.join(r) for r in g]
def small(rng):
    return fmt(rnd(rng, rng.randint(1, 6), rng.randint(1, 6), rng.choice([0.0, 0.2, 0.35])))
def brute(text):
    t = text.split(); R, C = int(t[0]), int(t[1]); g = t[2:2 + R]
    def go(i, j):            # plain recursion, every path walked
        if i >= R or j >= C or g[i][j] == '#': return 0
        if i == R - 1 and j == C - 1: return 1
        return go(i + 1, j) + go(i, j + 1)
    return str(go(0, 0) % MOD)
def tests():
    rng = random.Random(4); out = []
    out.append(fmt(['...', '.#.', '...']))                        # the sample
    out.append(fmt(['.']))                                        # 1 x 1
    out.append(fmt(['#']))                                        # blocked single cell
    out.append(fmt(['#..', '...']))                               # blocked start
    out.append(fmt(['...', '..#']))                               # blocked end
    out.append(fmt(['..#..', '.....', '.....']))                  # block in the first row
    out.append(fmt(['...', '#..', '...', '...']))                 # block in the first column... of a later row
    out.append(fmt(['.#.', '...', '...']))                        # first row cut: row 0 beyond block gets paths only from below
    out.append(fmt(['....']))                                     # one row
    out.append(fmt(['.', '.', '.', '#', '.']))                    # one column, cut
    for _ in range(4): out.append(small(rng))
    out.append(fmt(['.' * 1000] * 1000))                          # huge count: needs the modulo
    g = rnd(rng, 1000, 1000, 0.03); g[0] = '.' + g[0][1:]; g[-1] = g[-1][:-1] + '.'
    out.append(fmt(g))
    return out
