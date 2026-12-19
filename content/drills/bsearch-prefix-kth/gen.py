import random
def fmt(w, qs): return '%d %d\n%s\n%s\n' % (len(w), len(qs), ' '.join(map(str, w)), ' '.join(map(str, qs)))
def small(rng):
    n = rng.randint(1, 6); w = [rng.randint(1, 5) for _ in range(n)]
    return fmt(w, [rng.randint(1, sum(w)) for _ in range(rng.randint(1, 6))])
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; w = t[2:2 + n]; res = []
    for x in t[2 + n:2 + n + q]:
        run = 0                                        # walk the crates, subtracting until item x falls inside
        for i, c in enumerate(w, 1):
            if x <= run + c: res.append(str(i)); break
            run += c
    return '\n'.join(res)
def tests():
    rng = random.Random(7); out = []
    out.append(fmt([3, 1, 4, 2], [1, 3, 4, 5, 10]))        # the sample
    out.append(fmt([5], [1, 3, 5]))                        # n = 1
    out.append(fmt([1, 1, 1, 1], [1, 2, 3, 4]))            # every crate has one item
    out.append(fmt([2, 2, 2], [2, 4, 6]))                  # t is always the last item of a crate
    out.append(fmt([2, 2, 2], [1, 3, 5]))                  # t is always the first item of a crate
    out.append(fmt([10**9, 10**9, 10**9], [1, 10**9, 10**9 + 1, 3 * 10**9]))   # 3 * 10^9 > 2^31
    for _ in range(4): out.append(small(rng))
    n = 30000
    w = [rng.randint(1, 10**9) for _ in range(n)]; tot = sum(w)
    out.append(fmt(w, [rng.randint(1, tot) for _ in range(n)]))
    pre = 0; ends = []
    for v in w: pre += v; ends.append(pre)
    out.append(fmt(w, [rng.choice(ends) for _ in range(n)]))              # all borders
    out.append(fmt([10**9] * n, [3 * 10**13, 3 * 10**13 - 10**9, 1] * (n // 3) + [1] * (n % 3)))
    return out
