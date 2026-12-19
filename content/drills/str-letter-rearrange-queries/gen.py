import random
def fmt(s, qs): return '%d %d\n%s\n%s' % (len(s), len(qs), s, ''.join('%d %d\n' % x for x in qs))
def small(rng):
    n = rng.randint(1, 10); s = ''.join(rng.choice('abc' if rng.random() < .7 else 'abcd') for _ in range(n)); qs = []
    for _ in range(rng.randint(1, 8)):
        l = rng.randint(1, n); qs.append((l, rng.randint(l, n)))
    return fmt(s, qs)
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); s = t[2]; out = []
    for k in range(q):
        l, r = int(t[3 + 2 * k]), int(t[4 + 2 * k]); x = s[l - 1:r]
        odd = sum(1 for c in set(x) if x.count(c) % 2)
        out.append('%d %s' % (len(set(x)), 'YES' if odd <= 1 else 'NO'))
    return '\n'.join(out)
def tests():
    rng = random.Random(9); out = []
    out.append(fmt('abcaabb', [(1, 7), (2, 3), (4, 7), (3, 3), (1, 4)]))   # the sample
    out.append(fmt('a', [(1, 1)]))
    out.append(fmt('ab', [(1, 2), (1, 1), (2, 2)]))
    out.append(fmt('aabb', [(1, 4), (1, 2), (2, 3)]))              # even length, all counts even: YES
    out.append(fmt('abcab', [(1, 5), (1, 3), (2, 4)]))
    out.append(fmt('zzazz', [(1, 5), (2, 4), (3, 3)]))              # the letter z sits at index 1 and 5
    for _ in range(4): out.append(small(rng))
    n = 200000
    s = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n)); qs = []
    for _ in range(60000):
        l = rng.randint(1, n); qs.append((l, min(n, l + rng.randint(0, 3000))))
    out.append(fmt(s, qs))
    s = ''.join(rng.choice('ab') for _ in range(n)); qs = []
    for _ in range(60000):
        l = rng.randint(1, n); qs.append((l, rng.randint(l, n)))
    out.append(fmt(s, qs))
    out.append(fmt('a' * n, [(1, n), (1, n - 1), (5, n)]))
    return out
