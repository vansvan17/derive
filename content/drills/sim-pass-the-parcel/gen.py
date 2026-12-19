import random
from collections import deque
def fmt(cases): return '%d\n%s' % (len(cases), ''.join('%d\n%s\n' % (len(a), ' '.join(map(str, a))) for a in cases))
def small(rng):
    return fmt([[rng.choice([rng.randint(1, 8), rng.randint(1, 10**12)]) for _ in range(rng.randint(1, 8))] for _ in range(rng.randint(1, 3))])
def brute(text):
    # a different method: the holder is always the front of a deque; rotate, then remove the front
    t = text.split(); k = int(t[0]); p = 1; res = []
    for _ in range(k):
        n = int(t[p]); a = list(map(int, t[p + 1:p + 1 + n])); p += 1 + n
        dq = deque(range(1, n + 1)); order = []
        for x in a:
            dq.rotate(-((x - 1) % len(dq))); order.append(dq.popleft())
        res.append(' '.join(map(str, order)))
    return '\n'.join(res)
def tests():
    rng = random.Random(1); out = []
    out.append(fmt([[3, 1, 4, 1, 2], [10, 10, 10]]))             # the sample
    out.append(fmt([[1]]))
    out.append(fmt([[10**12]]))
    out.append(fmt([[1, 1, 1, 1, 1]]))                           # always the holder: 1 2 3 4 5 (a plus-1 skips)
    out.append(fmt([[2, 2, 2, 2, 2, 2]]))                        # always the next child
    out.append(fmt([[5, 5, 5, 5, 5]]))                           # leaver is often the last in the vector
    out.append(fmt([[3, 3, 3, 3, 3, 3, 3]]))
    out.append(fmt([[10**12] * 6, [10**12 - 1] * 6]))
    out.append(fmt([[7, 1], [1], [4, 4, 4, 4], [6, 6, 6, 6, 6, 6]]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([[rng.randint(1, 10**12) for _ in range(5000)]]))
    out.append(fmt([[rng.randint(1, 6) for _ in range(5000)]]))
    out.append(fmt([[5000 - i for i in range(5000)] , [10**12] * 5000]))
    out.append(fmt([[rng.randint(1, 10**12) for _ in range(rng.randint(1, 30))] for _ in range(500)]))
    return out
