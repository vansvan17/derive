import random
def fmt(a, S): return '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(1, 9) for _ in range(n)]
    return fmt(a, rng.randint(1, 25))
def brute(text):
    t = text.split(); n, S = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); c = 0
    for i in range(n):
        for j in range(i, n):
            if sum(a[i:j + 1]) <= S: c += 1
    return str(c)
def tests():
    rng = random.Random(14); n = 200000; out = []
    out.append(fmt([1, 2, 3, 1, 1], 5))                              # the sample
    out.append(fmt([5], 4))                                          # nothing fits: 0
    out.append(fmt([5], 5))
    out.append(fmt([9, 9, 1, 9], 8))                                 # window empties
    out.append(fmt([2, 2, 2, 2], 100))                               # everything: n(n+1)/2
    out.append(fmt([4, 4, 4, 4], 4))                                 # only single numbers: n
    for _ in range(4): out.append(small(rng))
    out.append(fmt([1] * 3000, 10**15))                              # 4501500, still int
    out.append(fmt([10**9] * 3000, 25 * 10**8))                         # the sum passes int
    out.append(fmt([10**9] * 2000, 10**9 - 1))                       # all too big, window empties every time
    out.append(fmt([1] * n, 10**15))                                 # 20000100000: needs long long
    out.append(fmt([rng.randint(1, 3) for _ in range(n)], 100000))
    out.append(fmt([rng.choice([1, 1, 1, 10**9]) for _ in range(n)], 50000))
    return out
