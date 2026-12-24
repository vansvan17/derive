import random, math
from itertools import permutations
def fmt(cases):
    return '%d\n%s' % (len(cases), ''.join('%d %d\n' % c for c in cases))
def one(n, k):
    if n <= 7:
        return ' '.join(map(str, list(permutations(range(1, n + 1)))[k - 1]))
    rest = list(range(1, n + 1)); res = []
    while rest:
        block = math.factorial(len(rest) - 1)   # count of arrangements per first value
        for v in rest:
            if k <= block: break
            k -= block
        res.append(v); rest.remove(v)
    return ' '.join(map(str, res))
def brute(text):
    t = list(map(int, text.split()))
    return '\n'.join(one(t[1 + 2 * i], t[2 + 2 * i]) for i in range(t[0]))
def tests():
    rng = random.Random(5); out = []
    out.append(fmt([(3, 4), (4, 1), (4, 24)]))                        # the sample
    out.append(fmt([(1, 1)]))                                         # n = 1
    out.append(fmt([(2, 1), (2, 2)]))
    out.append(fmt([(3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6)])) # all of n = 3
    out.append(fmt([(5, 1), (5, 120), (5, 61), (5, 60)]))
    out.append(fmt([(7, 5040), (7, 2520), (7, 2521)]))
    out.append(fmt([(20, 1)]))                                        # identity at n = 20
    out.append(fmt([(20, math.factorial(20))]))                       # reversed, needs 64-bit
    out.append(fmt([(20, math.factorial(20) - 1), (20, 2432902008176640000 // 2 + 1)]))
    out.append(fmt([(12, 123456789), (15, 10**12)]))
    for _ in range(3):
        cs = []
        for _ in range(5):
            n = rng.randint(1, 7); cs.append((n, rng.randint(1, math.factorial(n))))
        out.append(fmt(cs))
    cs = []
    for _ in range(100000):
        n = rng.randint(1, 20); cs.append((n, rng.randint(1, math.factorial(n))))
    out.append(fmt(cs))
    out.append(fmt([(20, rng.randint(1, math.factorial(20))) for _ in range(100000)]))
    return out
