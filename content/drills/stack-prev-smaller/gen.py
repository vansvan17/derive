import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); return fmt([rng.randint(1, 5) for _ in range(n)])
def brute(text):
    t = text.split(); n = int(t[0]); a = list(map(int, t[1:1 + n])); r = []
    for i in range(n):
        v = -1
        for j in range(i - 1, -1, -1):
            if a[j] < a[i]: v = a[j]; break
        r.append(v)
    return ' '.join(map(str, r))
def tests():
    rng = random.Random(4); n = 100000; out = []
    out.append(fmt([4, 2, 2, 5, 3, 1]))                 # the sample
    out.append(fmt([7]))
    out.append(fmt([5, 5, 5, 5]))                       # all equal: all -1
    out.append(fmt([1, 2, 3, 4, 5]))                    # 1 is never popped
    out.append(fmt([5, 4, 3, 2, 1]))                    # all -1, stack always one element
    out.append(fmt([1, 3, 5, 7, 9, 2]))                 # one small number pops many (needs while)
    out.append(fmt([2, 3, 3, 3, 2, 1, 1]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt(list(range(1, n + 1))))
    out.append(fmt([10**9] * 3000))
    out.append(fmt(list(range(n, 0, -1))))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(n)]))
    return out
