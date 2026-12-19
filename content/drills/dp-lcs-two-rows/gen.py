import random
def fmt(s, t): return s + '\n' + t + '\n'
def small(rng):
    k = rng.choice([2, 3, 4])
    return fmt(''.join(rng.choice('abcd'[:k]) for _ in range(rng.randint(1, 9))), ''.join(rng.choice('abcd'[:k]) for _ in range(rng.randint(1, 9))))
def brute(text):
    s, t = text.split()
    best = 0
    n = len(s)
    for mask in range(1 << n):           # every subsequence of s, checked against t greedily
        sub = [s[i] for i in range(n) if mask >> i & 1]
        if len(sub) <= best: continue
        p = 0
        for ch in t:
            if p < len(sub) and sub[p] == ch: p += 1
        if p == len(sub): best = len(sub)
    return str(best)
def tests():
    rng = random.Random(5); out = []
    out.append(fmt('abcbdab', 'bdcaba'))                          # the sample
    out.append(fmt('a', 'a'))
    out.append(fmt('a', 'b'))                                     # 0
    out.append(fmt('abc', 'abc'))
    out.append(fmt('abc', 'cba'))                                 # needs the diagonal from the previous row
    out.append(fmt('aab', 'ab'))
    out.append(fmt('ab', 'aab'))                                  # first string shorter than second
    out.append(fmt('xyzabc', 'abc'))
    out.append(fmt('a' * 9, 'aaa'))
    for _ in range(4): out.append(small(rng))
    out.append(fmt(''.join(rng.choice('ab') for _ in range(5000)), ''.join(rng.choice('ab') for _ in range(5000))))
    out.append(fmt('a' * 5000, 'a' * 5000))
    out.append(fmt(''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(5000)), ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(3000))))
    return out
