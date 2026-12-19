import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 7)
    return fmt([rng.randint(1, 6) for _ in range(n)])
def brute(text):
    t = text.split(); n = int(t[0]); piles = [(int(t[1 + i]), i + 1) for i in range(n)]
    out = []; total = 0; nid = n + 1
    while len(piles) > 1:
        piles.sort(); x = piles.pop(0); y = piles.pop(0)
        out.append('%d %d' % (x[1], y[1])); total += x[0] + y[0]; piles.append((x[0] + y[0], nid)); nid += 1
    out.append(str(total))
    return '\n'.join(out)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt([4, 3, 2, 6, 3]))                           # the sample
    out.append(fmt([7]))                                       # one pile: nothing to merge, total 0
    out.append(fmt([5, 5, 5, 5]))                              # ties: ids decide, new piles have big ids
    out.append(fmt([10**9, 10**9, 10**9]))                     # int overflow of a merged pile
    out.append(fmt([9, 1]))
    out.append(fmt([1, 2, 3, 4, 5, 6, 7, 8]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(3000)]))
    out.append(fmt([rng.randint(1, 5) for _ in range(20000)]))
    out.append(fmt([10**9] * 60000))                          # total ~1.7e15
    out.append(fmt([rng.randint(1, 10**9) for _ in range(50000)]))
    return out
