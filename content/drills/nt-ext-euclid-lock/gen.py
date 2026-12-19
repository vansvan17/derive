import random
def fmt(qs): return '%d\n%s\n' % (len(qs), '\n'.join('%d %d %d' % q for q in qs))
def small(rng):
    return fmt([(rng.randint(1, 30), rng.randint(1, 30), rng.randint(-60, 60)) for _ in range(rng.randint(1, 5))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for i in range(t[0]):
        a, b, c = t[1 + 3 * i:4 + 3 * i]
        ans = 'NO'
        if b <= 3000:
            for x in range(0, b + 1):                   # try x = 0, 1, 2, ... until b divides the rest
                if (c - a * x) % b == 0: ans = '%d %d' % (x, (c - a * x) // b); break
        else:                                           # big b: modular inverse of the built-in pow
            from math import gcd
            g = gcd(a, b)
            if c % g == 0:
                m = b // g; x = (c // g) * pow(a // g, -1, m) % m if m > 1 else 0
                ans = '%d %d' % (x, (c - a * x) // b)
        out.append(ans)
    return '\n'.join(out)
def tests():
    rng = random.Random(11); out = []
    B = 10**9
    out.append(fmt([(6, 4, 10), (3, 5, 1), (4, 6, 3)]))                         # the sample
    out.append(fmt([(1, 1, 0), (1, 1, 5), (1, 1, -5), (7, 1, 3), (1, 7, -3)]))  # smallest values, b = 1, c < 0
    out.append(fmt([(5, 3, 0), (6, 4, 0), (10, 10, 10), (10, 10, 20), (10, 10, 15)]))   # c = 0, a = b, no solution
    out.append(fmt([(12, 18, 6), (12, 18, -6), (12, 18, 30), (12, 18, 7), (18, 12, 6), (8, 12, 4)]))   # g > 1: reduce by b/g, not b
    out.append(fmt([(7, 5, -1), (7, 5, -2), (7, 5, -11), (5, 7, -11), (3, 8, -1), (13, 4, -50)]))     # x0 comes out negative
    out.append(fmt([(B, B - 1, B), (B - 1, B, -B), (B, B - 1, -B), (B - 1, B, B), (B, B, B), (B, B, B - 1)]))   # near the limits
    out.append(fmt([(999999937, 999999929, 1), (999999937, 999999929, -1), (999999929, 999999937, 123456789), (999999937, 1, -B)]))
    out.append(fmt([(2 * 499999993, 2 * 499999979, 2 * 123456789), (2 * 499999993, 2 * 499999979, -2 * 987654), (6 * 166666661, 4 * 249999991, 2 * 5)]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt([(rng.randint(1, B), rng.randint(1, B), rng.randint(-B, B)) for _ in range(40000)]))
    def friendly():
        g = rng.randint(1, 30000); a = g * rng.randint(1, B // g); b = g * rng.randint(1, B // g); c = g * rng.randint(-(B // g), B // g)
        return (a, b, c)
    out.append(fmt([friendly() for _ in range(40000)]))                         # g > 1 and a solution exists
    return out
