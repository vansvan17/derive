import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng): return fmt([rng.randint(-4, 4) for _ in range(rng.randint(1, 9))])
def brute(text):
    t = text.split(); n = int(t[0]); a = list(map(int, t[1:1 + n])); d = sorted(set(a)); r = {x: i + 1 for i, x in enumerate(d)}
    return '%d\n%s' % (len(d), ' '.join(str(r[x]) for x in a))
def tests():
    rng = random.Random(7); out = []
    out.append(fmt([50, -3, 50, 7, -3, 100]))                      # the sample
    out.append(fmt([42]))
    out.append(fmt([5, 5, 5, 5]))                                  # all equal: one distinct value
    out.append(fmt([9, 8, 7, 6, 5]))
    out.append(fmt([-10**9, 10**9, 0, 10**9, -10**9]))
    out.append(fmt([3, 3, 1, 1, 2, 2]))                            # duplicates in the middle of the sorted list
    for _ in range(5): out.append(small(rng))
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(3000)]))
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(100000)]))
    out.append(fmt([rng.randint(1, 100) for _ in range(60000)]))
    return out
