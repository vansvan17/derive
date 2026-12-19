import random, itertools
def fmt(cases):
    s = '%d\n' % len(cases)
    for c in cases: s += '%d\n%s\n' % (len(c), ' '.join(c))
    return s
def small(rng):
    return fmt([[''.join(rng.choice('012') for _ in range(rng.randint(1, 3))) for _ in range(rng.randint(1, 5))] for _ in range(rng.randint(1, 3))])
def brute(text):
    t = text.split(); T = int(t[0]); p = 1; res = []
    for _ in range(T):
        n = int(t[p]); p += 1; c = t[p:p + n]; p += n
        all_ = [''.join(q) for q in itertools.permutations(c)]      # try every order
        res.append(max(all_)); res.append(min(all_))
    return '\n'.join(res)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt([['01', '1', '10'], ['9', '91', '5', '56']]))     # the sample
    out.append(fmt([['7']]))
    out.append(fmt([['3', '30', '34', '5', '9']]))                   # plain text order gives the wrong glue
    out.append(fmt([['0', '0', '00', '0']]))                         # all zeros: no special case
    out.append(fmt([['12', '121'], ['121', '12'], ['1', '11', '111']]))
    out.append(fmt([['9', '91'], ['10', '1'], ['2', '20', '200']]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([['7'] * 60000]))                                 # all equal pieces: >= crashes
    big1 = '1' * 60000 + '2'; big2 = '1' * 60000
    out.append(fmt([[big1, big2]]))                                  # pieces far longer than any number type
    out.append(fmt([[''.join(rng.choice('0123456789') for _ in range(rng.randint(1, 6))) for _ in range(20000)]]))
    out.append(fmt([[''.join(rng.choice('01') for _ in range(rng.randint(1, 4))) for _ in range(40000)]]))   # many equal gluings
    out.append(fmt([[''.join(rng.choice('09') for _ in range(rng.randint(1, 3))) for _ in range(300)] for _ in range(30)]))
    return out
