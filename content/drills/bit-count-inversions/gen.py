import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); return fmt([rng.randint(1, rng.choice([3, 9, 30])) for _ in range(n)])
def brute(text):
    t = list(map(int, text.split())); n = t[0]; a = t[1:1 + n]
    return str(sum(1 for i in range(n) for j in range(i + 1, n) if a[i] > a[j]))
def tests():
    rng = random.Random(102); out = []; n = 200000
    out.append(fmt([3, 1, 2, 3, 1]))                            # the sample
    out.append(fmt([7]))                                        # n = 1
    out.append(fmt([4, 4, 4, 4]))                               # all equal: 0
    out.append(fmt([1, 2, 3, 4, 5]))                            # sorted: 0
    out.append(fmt([5, 4, 3, 2, 1]))
    out.append(fmt([10**9, 1, 10**9, 1, 10**9]))                # big values, equal ones
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(5000)]))
    out.append(fmt(list(range(n, 0, -1))))                      # 2e10 inversions: needs long long, n^2 is too slow
    out.append(fmt([rng.randint(1, 10**9) for _ in range(n)]))
    return out
