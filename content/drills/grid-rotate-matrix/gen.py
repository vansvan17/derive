import random
def fmt(a): return '%d %d\n%s\n' % (len(a), len(a[0]), '\n'.join(' '.join(map(str, r)) for r in a))
def rnd(rng, n, m, hi=100000): return [[rng.randint(0, hi) for _ in range(m)] for _ in range(n)]
def small(rng): return fmt(rnd(rng, rng.randint(1, 5), rng.randint(1, 5), 9))
def brute(text):
    # a different method: turn the table by repeating "transpose, then reverse every row"
    t = list(map(int, text.split())); n, m = t[0], t[1]; a = [t[2 + i * m:2 + (i + 1) * m] for i in range(n)]
    tr = [[a[i][j] for i in range(n)] for j in range(m)]
    return '\n'.join(' '.join(map(str, r[::-1])) for r in tr)
def tests():
    rng = random.Random(1); out = []
    out.append(fmt([[1, 2, 3], [4, 5, 6]]))                      # the sample
    out.append(fmt([[7]]))
    out.append(fmt([[1, 2, 3, 4, 5]]))                           # one row becomes one column
    out.append(fmt([[1], [2], [3], [4], [5]]))                   # one column becomes one row
    out.append(fmt([[1, 2], [3, 4]]))                            # a plain transpose would print 1 3 / 2 4
    out.append(fmt([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    out.append(fmt([[1, 2], [3, 4], [5, 6], [7, 8]]))            # tall: 4 x 2
    out.append(fmt([[0, 0, 0, 9]]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt(rnd(rng, 100, 1000)))
    out.append(fmt(rnd(rng, 1000, 100)))
    out.append(fmt(rnd(rng, 1000, 1)))
    return out
