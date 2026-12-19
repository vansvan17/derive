import random
def fmt(n, closed, ps): return '%d %d %d\n%s\n%s\n' % (n, len(ps), len(closed), ' '.join(map(str, closed)), ' '.join(map(str, ps)))
def small(rng):
    n = rng.randint(1, 9); k = rng.randint(0, n); closed = rng.sample(range(1, n + 1), k)
    return fmt(n, closed, [rng.randint(1, n) for _ in range(rng.randint(1, 12))])
def brute(text):
    L = text.split('\n'); n, m, k = map(int, L[0].split()); closed = list(map(int, L[1].split())); ps = list(map(int, L[2].split()))
    busy = [False] * (n + 2)
    for b in closed: busy[b] = True
    out = []
    for p in ps:
        x = p
        while x <= n and busy[x]: x += 1
        if x > n: out.append('0')
        else: busy[x] = True; out.append(str(x))
    return ' '.join(out)
def tests():
    rng = random.Random(106); out = []; n = 150000
    out.append(fmt(5, [2], [2, 2, 1, 5, 5]))                           # the sample
    out.append(fmt(1, [], [1, 1]))                                     # one bay: 1 then 0
    out.append(fmt(1, [1], [1]))                                       # the only bay is closed
    out.append(fmt(4, [], [4, 4, 3, 3, 3]))                            # last bay: needs the sentinel
    out.append(fmt(6, [2, 3, 4], [1, 2, 1, 1, 1, 1]))                  # closed bays in a row
    out.append(fmt(5, [1, 2, 3, 4, 5], [3, 1]))                        # everything closed
    out.append(fmt(6, [], [3, 1, 2, 2, 3, 6, 5, 4, 1]))                # wrong join (p) shows up here
    for _ in range(4): out.append(small(rng))
    out.append(fmt(n, [], [1] * n))                                    # all want bay 1: no compression is quadratic
    out.append(fmt(n, rng.sample(range(1, n + 1), n // 2), [rng.randint(1, n) for _ in range(n)]))
    return out
