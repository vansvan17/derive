import random
def fmt(L): return '%d\n%s\n' % (len(L), '\n'.join(L))
def expr(rng, depth, terms):
    parts = []
    for k in range(terms):
        if k: parts.append(rng.choice('+-*'))
        if depth > 0 and rng.random() < 0.35:
            parts.append('(' + expr(rng, depth - 1, rng.randint(1, 3)) + ')')
        else:
            parts.append(str(rng.choice([0, 1, 2, 3, 7, 10, 25, 100, 999, rng.randint(1, 50)])))
    return ''.join(parts)
def small(rng):
    return fmt([expr(rng, 2, rng.randint(1, 4)) for _ in range(rng.randint(1, 3))])
def brute(text):
    return '\n'.join(str(eval(s)) for s in text.split()[1:])
def tests():
    rng = random.Random(7); out = []
    out.append(fmt(['2+3*4', '10-3-2', '(1+2)*(30-4)']))      # the sample
    out.append(fmt(['0']))
    out.append(fmt(['12345']))                                # several digits
    out.append(fmt(['100-1-1-1', '64-4-4-4-4', '8-(3-2)', '8-3+2']))   # left to right; operand order
    out.append(fmt(['2*3+4', '2+3*4*5-6', '2*(3+4)*5', '1-2*3-4']))
    out.append(fmt(['(((7)))', '((2+3))*((4))', '1-(2-(3-(4-5)))']))
    out.append(fmt(['3-10', '2*3-100', '0-5*5']))             # negative results
    out.append(fmt(['1000000*1000000*1000000', '999999999*999999999+1']))   # needs long long
    for _ in range(4): out.append(small(rng))
    d = 40000; out.append(fmt(['(' * d + '1' + '+2)' * d]))                  # very deep brackets
    out.append(fmt(['+'.join('(%d*%d-%d)' % (rng.randint(100, 999), rng.randint(100, 999), rng.randint(1, 99)) for _ in range(9000))]))
    out.append(fmt(['-'.join(str(rng.randint(1, 9)) for _ in range(50000))]))   # long chain of minus
    out.append(fmt([expr(rng, 3, rng.randint(2, 6)) for _ in range(700)]))
    return out
