import random
def fmt(A, B): return '%d %d\n%s\n%s\n' % (len(A), len(B), ' '.join(map(str, A)), ' '.join(map(str, B)))
def small(rng):
    n = rng.randint(1, 6); m = rng.randint(1, 6)
    return fmt(sorted(rng.randint(-20, 20) for _ in range(n)), sorted(rng.randint(-20, 20) for _ in range(m)))
def brute(text):
    t = text.split(); n, m = int(t[0]), int(t[1]); A = list(map(int, t[2:2 + n])); B = list(map(int, t[2 + n:2 + n + m]))
    return str(min(abs(x - y) for x in A for y in B))
def tests():
    rng = random.Random(21); n = 200000; out = []
    out.append(fmt([1, 5, 9], [4, 8, 12]))                           # the sample
    out.append(fmt([7], [7]))                                        # smallest, gap 0
    out.append(fmt([7], [-3]))
    out.append(fmt([5, 100], [5, 200]))                              # best is the very first pair
    out.append(fmt([1, 2, 3], [100, 200]))                           # A is used up first
    out.append(fmt([100, 200], [1, 2, 3]))                           # B is used up first
    out.append(fmt([1, 100, 1000], [50, 51, 52, 990, 2000]))
    out.append(fmt([3, 3, 3], [3, 3]))                               # equal numbers repeat
    out.append(fmt([-2 * 10**9, -2 * 10**9], [2 * 10**9, 2 * 10**9]))    # gap 4 * 10^9 passes int
    out.append(fmt([2 * 10**9], [-2 * 10**9, -2 * 10**9 + 1]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt(sorted(rng.randint(-2 * 10**9, 2 * 10**9) for _ in range(30000)), sorted(rng.randint(-2 * 10**9, 2 * 10**9) for _ in range(30000))))
    out.append(fmt(list(range(0, 2 * n, 2)), list(range(1, 2 * n, 2))))   # n * m work is far too slow
    out.append(fmt([1] * n, [3] * n))
    return out
