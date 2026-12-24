import random, sys
if hasattr(sys, 'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
def fmt(a, b): return '%s\n%s\n' % (a, b)
def brute(text):
    a, b = text.split()
    return '%d\n%d' % (int(a) + int(b), int(a) * int(b))
def num(rng, d):
    return str(rng.randint(1, 9)) + ''.join(rng.choice('0123456789') for _ in range(d - 1))
def tests():
    rng = random.Random(23); out = []
    out.append(fmt('999', '25'))                                      # the sample
    out.append(fmt('0', '0'))
    out.append(fmt('0', '123456789'))                                 # product by 0: a single 0
    out.append(fmt('98765', '0'))
    out.append(fmt('1', '1'))
    out.append(fmt('9', '9'))                                         # carry makes a new digit
    out.append(fmt('999999', '1'))                                    # carry runs through all digits
    out.append(fmt('10', '10'))                                       # zeros inside the product
    out.append(fmt('1000000', '1000000'))
    out.append(fmt('99999999', '99999999'))
    out.append(fmt('5', '123456789012345678901234567890'))            # very different lengths
    out.append(fmt('12345678901234567890', '9'))
    for d1, d2 in [(5, 5), (8, 3), (20, 20)]:
        out.append(fmt(num(rng, d1), num(rng, d2)))
    out.append(fmt('9' * 2000, '9' * 2000))                           # all carries at the limit
    out.append(fmt(num(rng, 2000), num(rng, 1700)))
    return out
