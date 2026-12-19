import random, bisect
def fmt(cases): return '%d\n%s' % (len(cases), ''.join('%d\n%s\n' % (len(a), ' '.join(map(str, a))) for a in cases))
def small(rng): return fmt([[rng.randint(1, 8) for _ in range(rng.randint(1, 9))] for _ in range(rng.randint(1, 3))])
def brute(text):
    t = text.split(); t0 = int(t[0]); p = 1; out = []
    for _ in range(t0):
        n = int(t[p]); a = list(map(int, t[p + 1:p + 1 + n])); p += 1 + n; seen = []; meds = []
        for x in a:
            bisect.insort(seen, x); meds.append(seen[(len(seen) - 1) // 2])
        out.append(' '.join(map(str, meds))); out.append(str(sum(meds)))
    return '\n'.join(out)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt([[5, 2, 8, 1, 9, 3]]))                           # the sample
    out.append(fmt([[7]]))
    out.append(fmt([[4, 4, 4, 4]]))
    out.append(fmt([[10**9] * 5]))
    out.append(fmt([[1, 2, 3, 4, 5, 6, 7, 8], [8, 7, 6, 5, 4, 3, 2, 1]]))   # increasing, decreasing (+ second case: reset)
    out.append(fmt([[9, 9, 9, 9, 9, 9], [1, 1], [5]]))               # a later case must not see older numbers
    for _ in range(5): out.append(small(rng))
    out.append(fmt([[rng.randint(1, 10**9) for _ in range(rng.randint(1, 30))] for _ in range(300)]))
    out.append(fmt([[rng.randint(1, 10**9) for _ in range(100000)]]))
    out.append(fmt([[10**9 - i for i in range(30000)]]))
    out.append(fmt([[rng.randint(1, 5) for _ in range(40000)]]))
    return out
