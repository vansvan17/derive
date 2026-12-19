import random
def fmt(qs): return '%d\n%s\n' % (len(qs), '\n'.join('%d %d' % q for q in qs))
def lucky(x, m):
    s = str(x); return all(s[i] != s[i + 1] for i in range(len(s) - 1)) and sum(map(int, s)) % m == 0
def small(rng):
    return fmt([(rng.randint(1, rng.choice([9, 60, 600, 3000])), rng.randint(1, 12)) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = text.split(); q = int(t[0])
    return '\n'.join(str(sum(lucky(x, int(t[2 + 2 * i])) for x in range(1, int(t[1 + 2 * i]) + 1))) for i in range(q))
def tests():
    rng = random.Random(10); out = []
    out.append(fmt([(30, 1), (30, 3), (7, 2)]))                   # the sample
    out.append(fmt([(1, 1)]))                                     # smallest N: 1 is lucky
    out.append(fmt([(1, 2)]))                                     # 0
    out.append(fmt([(9, 1)]))                                     # one digit numbers (zero must not count or pair up)
    out.append(fmt([(10, 1), (100, 1), (1000, 1)]))
    out.append(fmt([(99, 1), (100, 5), (121, 4)]))                # twins after a real digit, 0 inside
    out.append(fmt([(5, 7), (3000, 1), (25, 30), (3000, 30)]))    # m and length change between questions
    out.append(fmt([(1000, 1), (9, 3), (1000, 7)]))               # short after long
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(10**18, 1), (10**18, 30), (999999999999999999, 1), (10**17, 2), (123456789012345678, 7)] + [(rng.randint(10**17, 10**18), rng.randint(1, 30)) for _ in range(30)]))
    out.append(fmt([(rng.randint(1, 10**18), rng.randint(1, 30)) for _ in range(200)]))
    out.append(fmt([(rng.randint(1, 10**rng.randint(1, 18)), rng.randint(1, 30)) for _ in range(200)]))
    return out
