import random
def fmt(cases): return '%d\n%s' % (len(cases), ''.join('%d\n%s\n' % (len(s), s) for s in cases))
def rs(rng, n, p=.5): return ''.join('1' if rng.random() < p else '0' for _ in range(n))
def small(rng):
    return fmt([rs(rng, rng.randint(1, 9), rng.choice([.3, .5, .7])) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = text.split(); T = int(t[0]); out = []; k = 1
    for _ in range(T):
        n = int(t[k]); s = t[k + 1]; k += 2; c = 0; b = 0
        for i in range(n):
            for j in range(i, n):
                x = s[i:j + 1]
                if x.count('1') == x.count('0'): c += 1; b = max(b, j - i + 1)
        out.append('%d %d' % (c, b))
    return '\n'.join(out)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt(['110100', '111']))              # the sample
    out.append(fmt(['1']))
    out.append(fmt(['01']))
    out.append(fmt(['0000']))
    out.append(fmt(['1010']))
    out.append(fmt(['0110', '0110', '1', '10']))    # the same balances come back in the next case (reset)
    out.append(fmt(['0011', '1100', '0101']))
    for _ in range(3): out.append(small(rng))
    n = 200000
    out.append(fmt(['10' * (n // 2)]))              # about n^2/4 stretches: overflows int
    out.append(fmt([rs(rng, n)]))
    out.append(fmt([rs(rng, rng.randint(1, 40)) for _ in range(5000)]))   # many cases: a reset per case, not per run
    return out
