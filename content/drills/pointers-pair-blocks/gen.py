import random
def fmt(a, S): return '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(2, 9); a = [rng.randint(1, 5) for _ in range(n)]
    return fmt(a, rng.randint(2, 10))
def brute(text):
    t = text.split(); n, S = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); c = 0
    for i in range(n):
        for j in range(i + 1, n):
            if a[i] + a[j] == S: c += 1
    return str(c)
def tests():
    rng = random.Random(22); n = 200000; out = []
    out.append(fmt([3, 1, 3, 5, 3, 4, 2], 6))                        # the sample
    out.append(fmt([1, 1], 2))                                       # smallest, one pair
    out.append(fmt([1, 2], 2))                                       # smallest, none
    out.append(fmt([4, 4, 4, 4, 4], 8))                              # one block: 10 pairs
    out.append(fmt([2, 2, 2, 6, 6, 6, 6], 8))                        # two blocks: 3 * 4
    out.append(fmt([5, 1, 5, 1, 5, 1, 5, 1], 6))                     # blocks 4 and 4 after sorting
    out.append(fmt([1, 2, 3, 3, 3, 4, 4, 5, 5, 5, 5], 6))            # blocks of different sizes on both sides
    out.append(fmt([1, 1, 1, 2, 2, 3, 3, 3, 3, 9], 4))               # 1+3 blocks and 2+2 in the middle
    out.append(fmt([7, 7, 7, 7], 10))                                # no pair
    out.append(fmt([2 * 10**9] * 3, 4 * 10**9))                     # sum of two passes int
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(50000)], 10**9))
    out.append(fmt([1] * (n // 2) + [2] * (n // 2), 3))              # 10^10 pairs: long long
    out.append(fmt([5] * n, 10))                                     # one huge block: about 2 * 10^10
    out.append(fmt([rng.randint(1, 30) for _ in range(n)], 31))      # few values, huge blocks
    return out
