import random
def fmt(d, q): return '%d %d\n%s\n%s\n' % (len(d), len(q), ' '.join(map(str, d)), ' '.join(map(str, q)))
def small(rng):
    m = rng.randint(1, 5); n = rng.randint(1, 7)
    return fmt(sorted(rng.sample(range(-15, 16), m)), sorted(rng.randint(-20, 20) for _ in range(n)))
def brute(text):
    t = text.split(); m, n = int(t[0]), int(t[1]); d = list(map(int, t[2:2 + m])); q = list(map(int, t[2 + m:2 + m + n]))
    res = []; total = 0
    for x in q:
        k = min(range(m), key=lambda i: (abs(d[i] - x), i)); res.append(str(k + 1)); total += abs(d[k] - x)
    return ' '.join(res) + '\n' + str(total)
def tests():
    rng = random.Random(23); out = []
    out.append(fmt([2, 10, 11], [1, 6, 8, 11, 20]))                  # the sample
    out.append(fmt([5], [5]))                                        # smallest
    out.append(fmt([3], [-5, 3, 3, 40]))                             # one depot, deliveries on both sides
    out.append(fmt([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 10]))        # j must jump 9 depots at once
    out.append(fmt([0, 10, 20, 30], [5, 15, 25, 35]))                # every delivery is a tie except the last
    out.append(fmt([0, 10], [-100, -100, 5, 5, 5, 100]))
    out.append(fmt([-10**9, 10**9], [-10**9, 0, 10**9]))             # distance 10^9, a tie in the middle
    out.append(fmt([-10**9], [10**9] * 3))                           # distances 2 * 10^9
    out.append(fmt([1, 100, 1000], [2, 2, 2, 50, 51, 99, 101, 600, 700, 2000]))
    for _ in range(4): out.append(small(rng))
    m = 20000
    out.append(fmt(sorted(rng.sample(range(-10**9, 10**9), m)), sorted(rng.randint(-10**9, 10**9) for _ in range(m))))
    out.append(fmt(list(range(-10**9, -10**9 + 90000, 3)), [10**9] * 3000))                  # total passes int
    out.append(fmt(list(range(0, 300000, 3)), list(range(200000, 300000))))                  # restarting j from 0 each time is n * m
    return out
