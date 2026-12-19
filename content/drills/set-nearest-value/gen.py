import random
def fmt(a, qs): return '%d %d\n%s\n%s\n' % (len(a), len(qs), ' '.join(map(str, a)), ' '.join(map(str, qs)))
def small(rng):
    a = [rng.randint(2, 9) for _ in range(rng.randint(1, 5))]
    return fmt(a, [rng.randint(1, 10) for _ in range(rng.randint(1, 6))])
def brute(text):
    t = text.split(); n, m = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); qs = list(map(int, t[2 + n:2 + n + m])); out = []
    for q in qs:
        hi = [x for x in a if x >= q]; lo = [x for x in a if x <= q]
        out.append('%s %s' % (min(hi) if hi else 'none', max(lo) if lo else 'none'))
    return '\n'.join(out)
def tests():
    rng = random.Random(5); out = []
    out.append(fmt([10, 20, 30, 20], [5, 10, 25, 30, 99]))       # the sample
    out.append(fmt([7], [7]))
    out.append(fmt([7], [1, 8]))                                  # below everything / above everything
    out.append(fmt([5, 5, 5], [4, 5, 6]))
    out.append(fmt([1, 10**9], [1, 2, 10**9 - 1, 10**9]))
    out.append(fmt([3, 8, 12], [3, 12]))                          # q equals the smallest / the largest
    for _ in range(5): out.append(small(rng))
    out.append(fmt([rng.randint(1, 1000) for _ in range(500)], [rng.randint(0, 1001) for _ in range(500)]))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(40000)], [rng.randint(1, 10**9) for _ in range(40000)]))
    a = [rng.randint(1, 10**9) for _ in range(40000)]
    out.append(fmt(a, [rng.choice(a) + rng.randint(-1, 1) for _ in range(40000)]))
    return out
