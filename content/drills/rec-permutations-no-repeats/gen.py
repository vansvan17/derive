import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 6); return fmt([rng.randint(1, 3) for _ in range(n)])
def brute(text):
    import itertools
    t = list(map(int, text.split())); n = t[0]; a = t[1:1 + n]
    perms = sorted(set(itertools.permutations(a)))
    lines = [' '.join(map(str, p)) for p in perms]
    lines.append(str(len(perms)))
    return '\n'.join(lines)
def tests():
    rng = random.Random(23); out = []
    out.append(fmt([1, 2, 1]))                                      # the sample
    out.append(fmt([7]))                                            # one value: 1 arrangement
    out.append(fmt([5, 5, 5]))                                      # all equal: 1 arrangement
    out.append(fmt([2, 1]))                                         # unsorted input
    out.append(fmt([1, 1, 2, 2]))                                   # 6 arrangements
    out.append(fmt([3, 1, 2]))                                      # all different: 6
    out.append(fmt([2, 2, 1, 1, 1]))
    out.append(fmt([1, 2, 2, 3, 3, 3]))
    out.append(fmt([10**9, 1, 10**9, 1]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([4, 8, 15, 16, 23, 42, 7, 9]))                   # 8! = 40320 lines
    out.append(fmt([1, 1, 2, 2, 3, 3, 4, 4]))                       # 2520 arrangements
    out.append(fmt([5] * 8))
    return out
