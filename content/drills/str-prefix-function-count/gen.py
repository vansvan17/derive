import random
def fmt(p, t): return '%s\n%s\n' % (p, t)
def small(rng):
    al = 'ab' if rng.random() < .7 else 'abc'
    return fmt(''.join(rng.choice(al) for _ in range(rng.randint(1, 5))), ''.join(rng.choice(al) for _ in range(rng.randint(1, 16))))
def brute(text):
    p, t = text.split(); m = len(p)
    return str(sum(1 for i in range(len(t) - m + 1) if t[i:i + m] == p))
def tests():
    rng = random.Random(5); out = []
    out.append(fmt('aba', 'ababacababa'))        # the sample
    out.append(fmt('a', 'a'))
    out.append(fmt('b', 'a'))
    out.append(fmt('abc', 'ab'))                 # word longer than the text
    out.append(fmt('aa', 'aaaa'))                # overlapping copies; also needs the separator
    out.append(fmt('aabaaab', 'aabaabaaab'))     # needs the fall-back loop to run more than once
    out.append(fmt('abab', 'abababab'))
    out.append(fmt('aaab', 'aaaaaab'))
    out.append(fmt('abaab', 'abaabaabaab'))
    out.append(fmt('aaaaa', 'aaaaaaaa'))         # long run of a: the fall-back must repeat
    for _ in range(3): out.append(small(rng))
    n = 200000
    out.append(fmt('a' * 100000, 'a' * n))
    out.append(fmt('ab' * 1000, ('ab' * 1000 + 'a') * 99))
    out.append(fmt('aab', ''.join(rng.choice('ab') for _ in range(n))))
    return out
