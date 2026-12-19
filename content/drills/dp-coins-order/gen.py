import random
def fmt(c, S, m): return '%d %d %d\n%s\n' % (len(c), S, m, ' '.join(map(str, c)))
def small(rng):
    n = rng.randint(1, 3); c = rng.sample(range(1, 7), n)
    return fmt(c, rng.randint(1, 12), rng.randint(0, 1))
def brute(text):
    t = text.split(); n, S, m = int(t[0]), int(t[1]), int(t[2]); c = list(map(int, t[3:3 + n]))
    def seq(rem):                       # every ordered way
        if rem == 0: return 1
        return sum(seq(rem - x) for x in c if x <= rem)
    def comb(rem, k):                   # non-increasing choice of kinds: each multiset once
        if rem == 0: return 1
        return sum(comb(rem - c[q], q) for q in range(k, n) if c[q] <= rem)
    return str((seq(S) if m else comb(S, 0)) % (10**9 + 7))
def tests():
    rng = random.Random(6); out = []
    out.append(fmt([1, 3], 4, 0))                                 # the sample
    out.append(fmt([1, 3], 4, 1))
    out.append(fmt([2], 3, 0))                                    # no way: 0
    out.append(fmt([2], 3, 1))
    out.append(fmt([5], 5, 0))
    out.append(fmt([10**9], 7, 1))                                # coin larger than S
    out.append(fmt([1, 2, 5], 11, 0))
    out.append(fmt([1, 2, 5], 11, 1))
    out.append(fmt([4, 2], 6, 0))                                 # unsorted input
    for _ in range(4): out.append(small(rng))
    out.append(fmt(list(range(1001, 1701, 7)), 100000, 1))      # sequences: huge, modulo
    out.append(fmt(sorted(rng.sample(range(1, 3000), 100)), 100000, 0))
    out.append(fmt(sorted(rng.sample(range(1, 3000), 100)), 100000, 1))
    return out
