import random
def fmt(s, qs): return '%d %d\n%s\n%s\n' % (len(s), len(qs), s, '\n'.join('%d %d %s' % q for q in qs))
def rq(rng, n, k, letters='abcdefghijklmnopqrstuvwxyz'):
    out = []
    for _ in range(k):
        l = rng.randint(1, n); r = rng.randint(l, n); out.append((l, r, rng.choice(letters)))
    return out
def small(rng):
    n = rng.randint(1, 8); L = 'abc'[:rng.randint(1, 3)]; s = ''.join(rng.choice(L) for _ in range(n))
    return fmt(s, rq(rng, n, rng.randint(1, 6), 'abcz'))
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); s = t[2]; res = []
    for k in range(q):
        l, r, c = int(t[3 + 3 * k]), int(t[4 + 3 * k]), t[5 + 3 * k]; res.append(str(s[l - 1:r].count(c)))
    return '\n'.join(res)
def tests():
    rng = random.Random(3); n = 200000; out = []
    out.append(fmt('abracada', [(1, 8, 'a'), (2, 4, 'b'), (5, 7, 'z')]))   # the sample
    out.append(fmt('q', [(1, 1, 'q'), (1, 1, 'a')]))                      # smallest n
    out.append(fmt('abcabc', [(1, 1, 'a'), (1, 3, 'a'), (4, 6, 'c'), (2, 5, 'b')]))   # l = 1; the first letter
    out.append(fmt('aabbaabb', [(3, 4, 'b'), (3, 4, 'a'), (5, 8, 'a'), (1, 8, 'b')]))   # letter seen earlier but not in range
    out.append(fmt('zzzzzz', [(1, 6, 'z'), (2, 5, 'z'), (3, 3, 'z'), (1, 6, 'a')]))
    for _ in range(4): out.append(small(rng))
    s = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n))
    out.append(fmt(s, rq(rng, n, 40000)))
    out.append(fmt('a' * n, [(1, n, 'a'), (2, n, 'a'), (1, n, 'b')] + rq(rng, n, 20000, 'ab')))
    out.append(fmt(''.join(rng.choice('ab') for _ in range(50000)), rq(rng, 50000, 50000, 'ab')))
    return out
