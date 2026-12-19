import random
def fmt(qs): return '%d\n%s\n' % (len(qs), '\n'.join('%d %d %d' % q for q in qs))
def small(rng):
    return fmt([(rng.randint(0, 30), rng.randint(0, 20), rng.randint(1, 40)) for _ in range(rng.randint(1, 5))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for i in range(t[0]):
        a, b, m = t[1 + 3 * i:4 + 3 * i]
        if b < 3000:
            r = 1 % m                      # multiply one by one
            for _ in range(b): r = r * a % m
        else:
            r = pow(a, b, m)               # huge exponent: the built-in
        out.append(str(r))
    return '\n'.join(out)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt([(2, 10, 1000), (7, 0, 13), (5, 3, 1)]))                        # the sample
    out.append(fmt([(0, 0, 7), (0, 5, 7), (1, 10**18, 2), (10**18, 10**18, 10**9)])) # 0^0 = 1, huge base
    out.append(fmt([(10**18, 3, 10**9 - 1), (10**18 - 1, 10**18, 999999937), (123456789012345678, 1, 10**9)]))  # a not reduced: a*a overflows
    out.append(fmt([(rng.randint(0, 10**18), rng.randint(0, 10**18), 1) for _ in range(5)] + [(5, 0, 1)]))   # m = 1, also with b = 0
    out.append(fmt([(3, 10**18, 10**9), (2, 10**18, 10**9 - 1), (10, 10**18, 10**9)]))
    out.append(fmt([(10**9 - 1, 10**9 + 2, 10**9), (999999999, 999999999, 999999999)]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt([(rng.randint(0, 10**18), rng.randint(0, 10**18), rng.randint(1, 10**9)) for _ in range(30000)]))
    out.append(fmt([(rng.randint(10**17, 10**18), rng.randint(10**17, 10**18), rng.randint(10**9 - 100, 10**9)) for _ in range(30000)]))
    return out
