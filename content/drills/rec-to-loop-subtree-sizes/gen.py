import random
def fmt(par): return '%d\n%s\n' % (len(par) + 1, ' '.join(map(str, par)))   # par = parents of vertices 2..n
def relabel(rng, par):
    # par[i] = parent of vertex i+2 in a tree labelled so parents come first; shuffle labels 2..n
    n = len(par) + 1; perm = list(range(2, n + 1)); rng.shuffle(perm)
    lab = {1: 1}
    for i, v in enumerate(range(2, n + 1)): lab[v] = perm[i]
    res = [0] * (n - 1)
    for v in range(2, n + 1): res[lab[v] - 2] = lab[par[v - 2]]
    return res
def randtree(rng, n, deep=False):
    par = []
    for v in range(2, n + 1):
        par.append(rng.randint(max(1, v - 3), v - 1) if deep else rng.randint(1, v - 1))
    return relabel(rng, par)
def brute(text):
    t = list(map(int, text.split())); n = t[0]; p = [0, 0] + t[1:n]
    dep = [0] * (n + 1); sz = [0] * (n + 1)
    for v in range(1, n + 1):                           # walk up from every vertex to the root
        u = v
        while True:
            sz[u] += 1                                  # v is inside the subtree of u
            if u == 1: break
            u = p[u]; dep[v] += 1
    return ' '.join(map(str, sz[1:])) + '\n' + ' '.join(map(str, dep[1:]))
def tests():
    rng = random.Random(29); out = []
    out.append(fmt([1, 1, 2, 2, 3]))                                # the sample
    out.append('1\n\n')                                             # a single vertex: no parents line content
    out.append(fmt([1]))
    out.append(fmt([1, 2, 3, 4, 5, 6]))                             # small chain, parents come first
    out.append(fmt([3, 4, 1, 1]))                                   # parent of 2 is 3: parents come after children
    out.append(fmt([1, 1, 1, 1, 1]))                                # star
    out.append(fmt([7, 1, 2, 3, 4, 5]))                             # 1 -> 3 -> 5 -> 7 -> 2 -> 4 -> 6, labels out of order
    for _ in range(3): out.append(fmt(randtree(rng, rng.randint(2, 12))))
    out.append(fmt(randtree(rng, 12, True)))
    n = 200000
    out.append(fmt(list(range(1, n))))                              # chain of full length, parents first
    out.append(fmt(list(range(3, n + 1)) + [1]))                    # chain 1 -> n -> n-1 -> ... -> 2: parents AFTER children
    out.append(fmt([1] * (n - 1)))                                  # star of full size
    out.append(fmt(randtree(rng, n)))
    return out
