import random
def fmt(cases): return '%d\n%s' % (len(cases), ''.join('%s %d\n' % c for c in cases))
def rs(rng, n, k): return ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz'[:k]) for _ in range(n))
def small(rng):
    return fmt([(rs(rng, rng.randint(1, 9), rng.randint(1, 3)), rng.randint(1, 4)) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = text.split(); res = []
    for k in range(int(t[0])):
        s, m = t[1 + 2 * k], int(t[2 + 2 * k]); n = len(s); c = 0
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = s[i:j]
                if max(sub.count(ch) for ch in set(sub)) <= m: c += 1
        res.append(str(c))
    return '\n'.join(res)
def tests():
    rng = random.Random(17); n = 200000; out = []
    out.append(fmt([('aabaa', 2), ('abc', 1)]))                      # the sample
    out.append(fmt([('a', 1)]))                                      # smallest
    out.append(fmt([('zzzz', 1)]))                                   # only single letters: 4
    out.append(fmt([('aaaaaa', 3), ('abab', 1)]))                    # state of the first case must not leak
    out.append(fmt([('abcabcabc', 2), ('zzyzz', 2), ('aaabbbaaa', 2)]))
    out.append(fmt([('ab', 5)]))                                     # m larger than the string
    out.append(fmt([('baaab', 1), ('aaabaaa', 2), ('abbbbba', 1)]))  # shrinking needs several steps
    out.append(fmt([('abcdefghijklmnopqrstuvwxyz', 1), ('zyxwvutsrqponmlkjihgfedcba', 2)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(rs(rng, 30, 2), rng.randint(1, 6)) for _ in range(5000)]))     # many cases
    out.append(fmt([('a' * n, n)]))                                  # every stretch: 20000100000
    out.append(fmt([(rs(rng, n, 3), 40000)]))
    out.append(fmt([(rs(rng, n, 26), 3)]))
    return out
