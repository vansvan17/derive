import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); return fmt([rng.randint(1, 5) for _ in range(n)])
def brute(text):
    t = list(map(int, text.split())); n = t[0]; a = t[1:1 + n]
    return str(sum(1 for i in range(n) for j in range(i + 1, n) if a[i] > a[j]))
def tests():
    rng = random.Random(7); out = []
    out.append(fmt([3, 1, 4, 1, 5, 2]))                              # the sample
    out.append(fmt([9]))
    out.append(fmt([4, 4, 4, 4, 4]))                                 # equal: 0
    out.append(fmt([1, 2, 3, 4, 5, 6, 7]))
    out.append(fmt([5, 4, 3, 2, 1]))                                 # 10
    out.append(fmt([2, 1, 2, 1]))                                    # ties between halves
    out.append(fmt([1, 1, 2, 2, 1, 1, 2, 2]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(1, 3) for _ in range(2000)]))        # lots of equal numbers
    out.append(fmt([rng.randint(1, 10**9) for _ in range(20000)]))
    out.append(fmt(list(range(200000, 0, -1))))                      # 2*10^10 inversions: int overflows
    out.append(fmt([rng.randint(1, 10**6) for _ in range(200000)]))
    return out
