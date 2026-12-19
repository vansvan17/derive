import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    return fmt([rng.randint(0, rng.choice([3, 15, 100])) for _ in range(rng.randint(1, 8))])
def brute(text):
    t = list(map(int, text.split())); a = t[1:1 + t[0]]
    return str(sum(a[i] ^ a[j] for i in range(len(a)) for j in range(i + 1, len(a))))
def tests():
    rng = random.Random(7); out = []
    out.append(fmt([1, 2, 3]))                       # the sample
    out.append(fmt([5]))                             # one number: no pairs
    out.append(fmt([7, 7, 7]))                       # all equal: 0
    out.append(fmt([0, 2**30 - 1]))                  # the top bit matters
    out.append(fmt([2**29, 0, 2**29, 0]))
    for _ in range(4): out.append(small(rng))
    n = 100000
    out.append(fmt([(2**30 - 1) * (i % 2) for i in range(n)]))        # 5*10^4 ones in every bit: int product overflows
    out.append(fmt([rng.randint(0, 2**30 - 1) for _ in range(n)]))
    out.append(fmt([rng.choice([0, 2**29, 2**30 - 1]) for _ in range(n)]))
    return out
