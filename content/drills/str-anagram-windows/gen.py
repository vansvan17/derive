import random
def fmt(s, p): return '%s\n%s\n' % (s, p)
def small(rng):
    k = rng.randint(2, 3); al = 'abc'[:k]
    s = ''.join(rng.choice(al) for _ in range(rng.randint(1, 10)))
    p = ''.join(rng.choice(al) for _ in range(rng.randint(1, 4)))
    return fmt(s, p)
def brute(text):
    s, p = text.split(); m = len(p); c = 0
    for i in range(len(s) - m + 1):
        if sorted(s[i:i + m]) == sorted(p): c += 1
    return str(c)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt('abcbac', 'cab'))                  # the sample
    out.append(fmt('a', 'a'))
    out.append(fmt('a', 'b'))
    out.append(fmt('ab', 'abc'))                      # word longer than text: 0
    out.append(fmt('bca', 'abc'))                     # text is exactly one window (first window counts)
    out.append(fmt('aaaa', 'aa'))                     # overlapping windows
    out.append(fmt('abcabcabd', 'abb'))
    out.append(fmt('abbabaab', 'aab'))                 # windows with the right size but wrong letters
    for _ in range(3): out.append(small(rng))
    n = 200000
    out.append(fmt('a' * n, 'a' * 100000))
    out.append(fmt(''.join(rng.choice('ab') for _ in range(n)), 'aab'))
    out.append(fmt(''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n)), 'abcdefghij'))
    return out
