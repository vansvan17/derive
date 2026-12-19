import random
from math import gcd
def fmt(a, C): return '%d %d\n%s\n' % (len(a), C, ' '.join(map(str, a)))
def small(rng):
    a = [rng.randint(1, 30) for _ in range(rng.randint(1, 5))]
    return fmt(a, rng.choice([5, 50, 500, 10**18]))
def brute(text):
    t = text.split(); n, C = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n]))
    g = 0; l = 1
    for x in a: g = gcd(g, x); l = l * x // gcd(l, x)       # exact big integers
    return '%d %s' % (g, 'BIG' if l > C else l)
def tests():
    rng = random.Random(7); out = []
    out.append(fmt([4, 6, 10], 100))                                       # the sample
    out.append(fmt([7], 7))                                                # one number, equal to C
    out.append(fmt([7], 6))                                                # one number over C: BIG
    out.append(fmt([6, 6, 6], 6))                                          # all equal, lcm exactly C
    out.append(fmt([999999937, 999999929, 1], 10**18))                     # lcm 999999866000...: just below C
    out.append(fmt([999999937, 999999929, 999999893], 10**18))             # third prime pushes it over, true product wraps
    out.append(fmt([2**29, 3**18, 5**12, 7**10, 999999937, 13], 10**18))
    out.append(fmt([10**9, 10**9 - 1, 10**9 - 3, 999999937, 999999929, 10**9 - 7], 10**18))   # overflows early, then more numbers
    out.append(fmt([3 * 333333349, 3 * 333333361, 3 * 333333367, 15, 999999999], 10**18))   # BIG after three numbers, the gcd 
    out.append(fmt([3 * 333333349, 3 * 333333361, 3 * 333333367, 5, 7], 10**18))           # BIG early, gcd drops to 1 only at the end
    out.append(fmt([8, 12, 20], 60))
    for _ in range(2): out.append(small(rng))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(60000)], 10**18))
    out.append(fmt([rng.choice([2**k for k in range(30)]) * 1 for _ in range(60000)], 10**18))   # lcm stays small, gcd is a power of two
    return out
