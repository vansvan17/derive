import random
def fmt(a, S): return '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(1, 9) for _ in range(n)]
    return fmt(a, rng.randint(1, 30))
def brute(text):
    t = text.split(); n, S = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); best = 0
    for i in range(n):
        for j in range(i, n):
            if sum(a[i:j + 1]) >= S and (best == 0 or j - i + 1 < best): best = j - i + 1
    return str(best)
def tests():
    rng = random.Random(13); n = 200000; out = []
    out.append(fmt([2, 3, 1, 2, 4, 3], 7))                           # the sample
    out.append(fmt([5], 6))                                          # nothing: 0
    out.append(fmt([5], 5))                                          # exactly equal
    out.append(fmt([1, 2, 3], 7))                                    # whole array too small: 0
    out.append(fmt([1, 2, 3], 6))                                    # needs the whole array
    out.append(fmt([4, 1, 1, 1, 4], 4))                              # a single number is enough
    out.append(fmt([1, 1, 1, 1, 1, 5, 1, 1], 6))
    out.append(fmt([3, 1, 4, 1, 5, 9, 2, 6], 15))                    # equality at the end of the shrink
    for _ in range(4): out.append(small(rng))
    out.append(fmt([10**9] * 3000, 10**15))                          # 3 * 10^12 < S: 0, big values
    out.append(fmt([10**9] * 1000, 7 * 10**11))                      # int overflow of the sum
    out.append(fmt([1] * n, n))                                      # the whole array, and slow if quadratic
    out.append(fmt([rng.randint(1, 5) for _ in range(n)], 250000))
    return out
