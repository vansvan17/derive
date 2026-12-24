import random
def fmt(ops):
    return '%d\n%s\n' % (len(ops), '\n'.join('pop' if o is None else 'push %d' % o for o in ops))
def brute(text):
    lines = text.split('\n'); m = int(lines[0]); cur = []; out = []
    for ln in lines[1:1 + m]:
        w = ln.split()
        if w[0] == 'push': cur.append(int(w[1]))
        elif cur:
            v = min(cur); cur.remove(v); out.append(str(v))
        else: out.append('empty')
    return '\n'.join(out)
def small(rng):
    return fmt([None if rng.random() < 0.4 else rng.randint(1, 9) for _ in range(rng.randint(5, 25))])
def tests():
    rng = random.Random(21); out = []
    out.append(fmt([5, 3, 8, None, 1, None, None, None, None]))      # the sample
    out.append(fmt([None]))                                           # pop on empty
    out.append(fmt([4, None, None]))                                  # pop the last element, then empty
    out.append(fmt([2, 2, 2, None, None, None, None]))                # equal values
    out.append(fmt([9, 8, 7, 6, 5, 4, 3, 2, 1] + [None] * 10))       # each push goes to the top
    out.append(fmt([1, 2, 3, 4, 5, 6, 7] + [None] * 8))              # already in order
    out.append(fmt([5, 1, None, 6, None, 2, None, None, None]))       # one-child case after pops
    out.append(fmt([3, 1, 2, None, 5, None, None, 4, None, None, None]))
    for _ in range(6): out.append(small(rng))
    m = 200000
    out.append(fmt([rng.randint(1, 10**9) for _ in range(m // 2)] + [None] * (m // 2)))
    ops = []
    for _ in range(m): ops.append(None if rng.random() < 0.45 else rng.randint(1, 10**9))
    out.append(fmt(ops))
    out.append(fmt([10**9 - i for i in range(m // 2)] + [None] * (m // 2)))
    return out
