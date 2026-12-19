import random
def small(rng):
    return ''.join(rng.choice('ab' if rng.random() < .5 else 'abc') for _ in range(rng.randint(1, 12))) + '\n'
def brute(text):
    s = text.split()[0]; out = []
    import itertools
    for ch, grp in itertools.groupby(s): out.append(ch + str(len(list(grp))))
    return ''.join(out)
def tests():
    rng = random.Random(4); out = []
    out.append('aaabccdddd\n')                 # the sample
    out.append('z\n')
    out.append('zz\n')
    out.append('ab\n')                         # last group has length 1
    out.append('abbb\n')                       # last group is long
    out.append('aabb\n')
    out.append('abab\n')
    for _ in range(4): out.append(small(rng))
    out.append('q' * 200000 + '\n')            # a count with six digits
    out.append('a' * 100000 + 'b' * 99999 + 'a' + '\n')
    out.append(''.join(rng.choice('ab') for _ in range(100000)) + '\n')
    return out
