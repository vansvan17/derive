import random, itertools
def fmt(cases): return '%d\n%s\n' % (len(cases), '\n'.join('%d %s' % (k, s) for k, s in cases))
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 3)):
        n = rng.randint(1, 8); s = ''.join(rng.choice('0123456789' if rng.random() < .5 else '012') for _ in range(n))
        cs.append((rng.randint(0, n), s))
    return fmt(cs)
def brute(text):
    t = text.split(); out = []
    for q in range(int(t[0])):
        k = int(t[1 + 2 * q]); s = t[2 + 2 * q]; n = len(s); best = None
        for keep in itertools.combinations(range(n), n - k):
            v = int(''.join(s[i] for i in keep) or '0')
            if best is None or v < best: best = v
        out.append(str(best))
    return '\n'.join(out)
def tests():
    rng = random.Random(9); out = []
    out.append(fmt([(3, '1432219'), (1, '10200'), (2, '10')]))   # the sample
    out.append(fmt([(0, '5')]))
    out.append(fmt([(1, '5')]))                                  # nothing stays: 0
    out.append(fmt([(2, '12345'), (1, '99'), (3, '1111')]))      # non-decreasing: all rubbings are left at the end
    out.append(fmt([(2, '100'), (1, '1000'), (3, '9000'), (4, '10203')]))   # zeros in front / only zeros stay
    out.append(fmt([(3, '123450'), (4, '987654'), (2, '4321')])) # one digit must pop several (while)
    out.append(fmt([(2, '0000'), (0, '007'), (1, '0102'), (5, '0000000')]))  # tickets with leading zeros
    out.append(fmt([(3, '1432219'), (0, '123'), (1, '21'), (2, '3333')]))
    out.append(fmt([(2, '321'), (4, '55555'), (1, '1')]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt([(1, '1' + '0' * 99999)]))                    # 99999 zeros in front of 0
    out.append(fmt([(50000, '9876543210' * 10000)]))
    out.append(fmt([(30000, ''.join(rng.choice('0123456789') for _ in range(60000))), (0, '1' * 40000)]))
    cs = []
    for _ in range(5000):
        z = ''.join(rng.choice('0123456789') for _ in range(rng.randint(1, 6))); cs.append((rng.randint(0, len(z)), z))
    out.append(fmt(cs))
    return out
