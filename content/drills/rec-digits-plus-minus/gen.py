import random
def fmt(s, T): return '%s %d\n' % (s, T)
def small(rng):
    n = rng.randint(1, 7); s = ''.join(rng.choice('0123456789') for _ in range(n))
    return fmt(s, rng.randint(-20, 120))
def brute(text):
    import itertools, re
    s, T = text.split(); T = int(T); L = len(s); c = 0
    for ops in itertools.product(['', '+', '-'], repeat=L - 1):
        expr = s[0]
        for o, ch in zip(ops, s[1:]): expr += o + ch
        toks = re.findall(r'[+-]?\d+', expr)
        if any(len(x.lstrip('+-')) > 1 and x.lstrip('+-')[0] == '0' for x in toks): continue
        if sum(int(x) for x in toks) == T: c += 1
    return str(c)
def tests():
    rng = random.Random(26); out = []
    out.append(fmt('1203', 15))                                       # the sample
    out.append(fmt('5', 5))                                         # one digit: no operator at all
    out.append(fmt('5', -5))                                        # the first number has no sign
    out.append(fmt('0', 0))                                         # single 0 is a legal number
    out.append(fmt('00', 0))                                        # glued 00 is illegal: only 0+0, 0-0
    out.append(fmt('105', 15))                                      # 10+5; 105 and 1+05 style are checked
    out.append(fmt('1005', 105))                                    # 1+0+0+5 needs 0s as single digits
    out.append(fmt('1111', 0))
    out.append(fmt('9999', 9999))
    out.append(fmt('999', -9))
    out.append(fmt('100', 100))
    for _ in range(3): out.append(small(rng))
    out.append(fmt('9876543210', 100))                              # 10 digits
    out.append(fmt('9999999999', 9999999999))                       # glued number 9999999999 overflows int
    out.append(fmt('1234567890', 1234567890))
    return out
