import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); return fmt([rng.randint(0, 6) for _ in range(n)])
def brute(text):
    t = text.split(); n = int(t[0]); h = list(map(int, t[1:1 + n])); best = 0
    for i in range(n):
        m = h[i]
        for j in range(i, n):
            m = min(m, h[j]); best = max(best, m * (j - i + 1))
    return str(best)
def tests():
    rng = random.Random(5); n = 100000; out = []
    out.append(fmt([2, 1, 5, 6, 2, 3]))                  # the sample
    out.append(fmt([7]))
    out.append(fmt([0]))                                 # answer 0
    out.append(fmt([0, 0, 0]))
    out.append(fmt([1, 2, 3, 4, 5]))                     # bars left on the stack at the end (needs the sentinel)
    out.append(fmt([5, 4, 3, 2, 1]))
    out.append(fmt([3, 3, 3, 3]))                        # equal bars: the width must still cover all of them
    out.append(fmt([2, 4, 4, 2]))                        # lowest bar is at both ends, stack becomes empty after the pop
    out.append(fmt([6, 2, 5, 4, 5, 1, 6]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt([10**9] * 100000))                    # 10^14: needs long long
    out.append(fmt([10**9] * 3000 + [0] + [10**9] * 3000))
    out.append(fmt([rng.randint(0, 10**9) for _ in range(n)]))
    out.append(fmt(list(range(1, 50001)) + list(range(50000, 0, -1))))
    return out
