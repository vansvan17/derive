import random
def fmt(s, qs): return '%d %d\n%s\n%s' % (len(s), len(qs), s, ''.join('%d %d %d\n' % x for x in qs))
def small(rng):
    n = rng.randint(1, 12); s = ''.join(rng.choice('ab') for _ in range(n)); qs = []
    for _ in range(rng.randint(1, 10)):
        ln = rng.randint(1, n); qs.append((rng.randint(1, n - ln + 1), rng.randint(1, n - ln + 1), ln))
    return fmt(s, qs)
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); s = t[2]; out = []
    for k in range(q):
        x, y, ln = int(t[3 + 3 * k]), int(t[4 + 3 * k]), int(t[5 + 3 * k])
        out.append('YES' if s[x - 1:x - 1 + ln] == s[y - 1:y - 1 + ln] else 'NO')
    return '\n'.join(out)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt('abcabcab', [(1, 4, 3), (1, 4, 5), (2, 5, 4), (1, 2, 1), (3, 6, 3)]))   # the sample
    out.append(fmt('a', [(1, 1, 1)]))
    out.append(fmt('ab', [(1, 2, 1), (1, 1, 2), (2, 2, 1)]))
    out.append(fmt('aaaa', [(1, 2, 3), (1, 2, 2), (2, 2, 3), (1, 4, 1)]))
    out.append(fmt('abab', [(1, 3, 2), (2, 4, 1), (1, 2, 2)]))
    out.append(fmt('zyxzyx', [(1, 4, 3), (1, 3, 3), (4, 4, 3)]))              # 'z' is the largest letter value
    for _ in range(4): out.append(small(rng))
    n = 200000
    per = ''.join(rng.choice('abcdef') for _ in range(5)); s = (per * (n // 5 + 1))[:n]
    s = s[:n // 2] + 'b' + s[n // 2 + 1:]
    qs = []
    for _ in range(50000):
        ln = rng.randint(1, 100000); x = rng.randint(1, n - ln + 1)
        y = x + 5 * rng.randint(0, (n - ln + 1 - x) // 5) if rng.random() < .7 else rng.randint(1, n - ln + 1)
        qs.append((x, y, ln))
    out.append(fmt(s, qs))
    s2 = ''.join(rng.choice('ab') for _ in range(n)); qs = []
    for _ in range(50000):
        ln = rng.randint(1, 30); qs.append((rng.randint(1, n - ln + 1), rng.randint(1, n - ln + 1), ln))
    out.append(fmt(s2, qs))
    out.append(fmt('a' * n, [(1, n, 1), (1, 2, n - 1), (1, 1, n)]))
    return out
