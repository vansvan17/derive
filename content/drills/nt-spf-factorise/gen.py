import random
def fmt(xs): return '%d\n%s\n' % (len(xs), '\n'.join(map(str, xs)))
def small(rng):
    return fmt([rng.randint(1, 200) for _ in range(rng.randint(1, 6))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for x in t[1:1 + t[0]]:
        parts = []; p = 2                                  # trial division
        while x > 1:
            e = 0
            while x % p == 0: x //= p; e += 1
            if e: parts.append('%d^%d' % (p, e))
            p += 1
        out.append(' '.join(parts) if parts else '1')
    return '\n'.join(out)
def tests():
    rng = random.Random(5); N = 10**6; out = []
    out.append(fmt([12, 1, 97, 360]))                                    # the sample
    out.append(fmt([1]))                                                 # only 1
    out.append(fmt([2, 3, 4, 1, 1]))
    out.append(fmt([N, 999983, 999999, 2**19, 3**12, 1]))                # x = N, the largest prime below N
    out.append(fmt([2 * 3 * 5 * 7 * 11 * 13 * 17, 510510, 720720, 2 * 499979]))
    out.append(fmt([4, 9, 25, 49, 121, 169, 961, 997 * 997]))            # squares of primes
    for _ in range(3): out.append(small(rng))
    out.append(fmt(list(range(1, 3001))))
    out.append(fmt([rng.randint(1, N) for _ in range(100000)]))
    out.append(fmt([rng.choice([N, N - 1, 2**19, 3**12, 720720, 999983]) for _ in range(20000)]))
    return out
