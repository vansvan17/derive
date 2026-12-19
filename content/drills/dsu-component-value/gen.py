import random
def case(g, ev): return '%d %d\n%s\n%s' % (len(g), len(ev), ' '.join(map(str, g)), ''.join(' '.join(map(str, e)) + '\n' for e in ev))
def fmt(cases): return '%d\n%s' % (len(cases), ''.join(cases))
def rcase(rng, nmax, qmax, gmax):
    n = rng.randint(1, nmax); g = [rng.randint(1, gmax) for _ in range(n)]; ev = []
    for _ in range(rng.randint(1, qmax)):
        ev.append((1, rng.randint(1, n), rng.randint(1, n)) if rng.random() < .5 else (2, rng.randint(1, n)))
    ev.append((2, rng.randint(1, n))); return case(g, ev)
def small(rng): return fmt([rcase(rng, 7, 10, 20) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = list(map(int, text.split())); k = 1; out = []
    for _ in range(t[0]):
        n, q = t[k], t[k + 1]; k += 2; g = [0] + t[k:k + n]; k += n; lab = list(range(n + 1))
        for _ in range(q):
            if t[k] == 1:
                x, y = lab[t[k + 1]], lab[t[k + 2]]; lab = [x if v == y else v for v in lab]; k += 3
            else:
                m = [i for i in range(1, n + 1) if lab[i] == lab[t[k + 1]]]
                out.append('%d %d %d' % (sum(g[i] for i in m), min(g[i] for i in m), len(m))); k += 2
    return '\n'.join(out)
def tests():
    rng = random.Random(109); out = []
    out.append(fmt([case([5, 3, 8, 6], [(1, 1, 2), (2, 1), (1, 3, 4), (1, 4, 3), (2, 4), (1, 2, 4), (2, 3)]),
                    case([7, 1], [(2, 2), (1, 1, 2), (2, 1)])]))                     # the sample
    out.append(fmt([case([4], [(2, 1), (1, 1, 1), (2, 1)])]))                        # one village
    out.append(fmt([case([2, 9], [(1, 1, 2), (1, 2, 1), (1, 1, 2), (2, 2)])]))       # repeated bridge: no double count
    out.append(fmt([case([3, 3, 3], [(1, 1, 2), (2, 3)]), case([9, 9, 9], [(2, 1), (2, 2), (2, 3)])]))   # nothing left over from case 1
    out.append(fmt([case([10, 20, 30, 40, 50], [(1, 5, 4), (1, 3, 2), (2, 2), (1, 1, 3), (2, 4), (2, 5)]),
                    case([50, 40, 30, 20, 10], [(1, 1, 2), (1, 2, 3), (2, 1), (1, 4, 5), (1, 5, 1), (2, 4)])]))   # minimum comes from the smaller / bigger side
    out.append(fmt([case([10**9] * 3, [(1, 1, 2), (1, 2, 3), (2, 1), (2, 3)])]))     # sums over int
    out.append(fmt([case([6, 2, 9, 4, 7, 3], [(1, 1, 2), (1, 3, 4), (1, 5, 6), (1, 4, 2), (2, 1), (1, 6, 3), (2, 5), (2, 6)])]))   # both sizes equal / not
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rcase(rng, 3, 2, 9) for _ in range(10000)]))                      # many small cases: no full-size reset
    n = 60000; ev = [(1, i, i + 1) for i in range(1, n)] + [(2, rng.randint(1, n)) for _ in range(20000)] + [(1, 7, 7)] * 5000 + [(2, 1)]
    out.append(fmt([case([rng.randint(1, 10**5) for _ in range(n)], ev)]))
    return out
