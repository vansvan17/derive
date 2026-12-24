import random
def fmt(a, qs):
    return '%d\n%s\n%d\n%s\n' % (len(a), ' '.join(map(str, a)), len(qs), '\n'.join(map(str, qs)))
def brute(text):
    t = list(map(int, text.split())); n = t[0]; a = t[1:1 + n]; q = t[1 + n]; out = []
    for x in t[2 + n:2 + n + q]:
        pos = n + 1
        for i in range(n):
            if a[i] >= x: pos = i + 1; break
        out.append('%d %d' % (pos, sum(1 for v in a if v == x)))
    return '\n'.join(out)
def small(rng):
    n = rng.randint(1, 9); a = sorted(rng.randint(1, 6) for _ in range(n))
    return fmt(a, [rng.randint(1, 7) for _ in range(6)])
def tests():
    rng = random.Random(3); out = []
    out.append(fmt([1, 3, 3, 3, 7, 9], [3, 4, 10, 1, 2]))        # the sample
    out.append(fmt([5], [5, 4, 6]))                                   # n = 1
    out.append(fmt([2, 2, 2, 2], [2, 1, 3]))                          # one equal run
    out.append(fmt([1, 2, 3, 4, 5], [1, 5, 6, 3]))                    # first / last / none
    out.append(fmt([4, 4, 5, 5, 5, 8, 8], [4, 5, 8, 6, 9, 3]))
    out.append(fmt([1, 1, 2], [1, 2, 3]))                             # run at the very start
    out.append(fmt([3, 7, 7], [7, 8, 2]))                             # run at the very end
    out.append(fmt([10, 20, 30], [15, 25, 5, 35]))                    # values between elements
    for _ in range(5): out.append(small(rng))
    n = 200000
    out.append(fmt([7] * n, [7, 6, 8] * 66666))                       # equal run at the limit
    out.append(fmt(sorted(rng.randint(1, 10**9) for _ in range(n)),
                   [rng.randint(1, 10**9) for _ in range(200000)]))
    out.append(fmt(sorted(rng.randint(1, 1000) for _ in range(n)),
                   [rng.randint(0, 1001) for _ in range(200000)]))   # many repeats
    return out
