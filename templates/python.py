# ---------- PYTHON QUICK REFERENCE (every line here runs: python3 templates/python.py) ----------
import sys, heapq, bisect, math
from collections import defaultdict, Counter, deque
from itertools import permutations, combinations, product, accumulate
from functools import lru_cache

# --- input / output ---
# data = sys.stdin.buffer.read().split(); n = int(data[0])      all tokens at once (fastest)
# input = sys.stdin.readline; n = int(input()); a = list(map(int, input().split()))
# s = input().strip()            a line as a string (strip removes the newline)
# print(*a)   print(' '.join(map(str, a)))   print('\n'.join(out))   print(f'{x:.9f}')
# sys.setrecursionlimit(300000)  before any deep recursion (better: write a loop)

# --- dict ---
d = {}                           # or {'a': 1, 'b': 2}
d['x'] = 5                       # set
d['x'] += 1                      # change (KeyError if the key is missing)
got = d.get('y', 0)              # read with a default, does NOT insert         -> 0
d['y'] = d.get('y', 0) + 1       # count without defaultdict
if 'x' in d: pass                # key test (never: if d['x'])
for k in d: pass                 # keys, in insertion order
for k, v in d.items(): pass      # key and value together
for v in d.values(): pass        # values only
ks = sorted(d)                   # sorted keys
byval = sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))   # biggest value first, ties by key
d.pop('x')                       # remove and return (d.pop('x', None) if it may be missing)
best = max(d, key=d.get)         # the key with the largest value
d.setdefault('lst', []).append(3)   # make the list on first use
cnt = defaultdict(int); cnt['a'] += 1     # missing key starts at 0 (reading cnt[k] INSERTS k)
g = defaultdict(list); g[1].append(2)     # adjacency lists
c = Counter([1, 1, 2]); c[1]; c.most_common(1)   # counts: c[1] == 2, [(1, 2)]; missing key -> 0
pos = {x: i for i, x in enumerate([7, 8, 9])}    # dict comprehension: value -> index

# --- list ---
a = [3, 1, 2]
a.append(4); a.pop(); a[-1]; a[::-1]; a[1:3]      # last, reversed copy, slice [1, 3)
a.sort(); a.sort(reverse=True); b = sorted(a, key=lambda x: (x % 2, -x))
for i, x in enumerate(a): pass                    # index and value
for x, y in zip(a, a[1:]): pass                   # neighbours
grid = [[0] * 3 for _ in range(2)]                # 2D list. NEVER [[0] * 3] * 2 (rows shared)
sq = [x * x for x in a if x > 1]                  # comprehension with a filter
pre = [0] + list(accumulate(a))                   # prefix sums: sum of a[l:r] = pre[r] - pre[l]
i = bisect.bisect_left(sorted(a), 2)              # first index with value >= 2 (bisect_right: > 2)
mx, mn, tot = max(a), min(a), sum(a)

# --- string ---
s = 'abca'
s[::-1]; s.count('a'); s.find('c'); ''.join(sorted(s)); list(s)   # find gives -1 if absent
ord('a'); chr(97); int('101', 2); bin(5)[2:]; bin(5).count('1'); (5).bit_length()
t = ''.join(['ab', 'cd'])        # build strings with join, never += inside a big loop

# --- set / tuple ---
st = {1, 2}; st.add(3); st.discard(9); 2 in st; st & {2, 5}; st | {7}; st - {1}
pairs = sorted([(2, 'b'), (1, 'z')])              # tuples sort by first, then second

# --- heap (min-heap only) / deque ---
h = []; heapq.heappush(h, 5); heapq.heappush(h, 2); small = heapq.heappop(h)   # 2
heapq.heappush(h, -7); big = -heapq.heappop(h)    # max-heap: push the negative
heapq.heapify(a)                                  # list -> heap in O(n); h[0] is the smallest
q = deque([1]); q.append(2); q.appendleft(0); q.popleft(); q.pop()

# --- numbers ---
7 // 2; -7 // 2; -7 % 3; divmod(7, 2)             # 3, -4 (floors!), 2 (never negative), (3, 1)
pow(2, 10, 1000); pow(3, -1, 7)                   # power mod m; inverse mod m (needs gcd 1)
math.gcd(12, 18); math.isqrt(17); math.comb(5, 2); math.factorial(5)   # 6, 4, 10, 120
x = 10 ** 30 + 1                                  # integers never overflow
INF = float('inf')                                # avoid float division: use // and isqrt
list(permutations([1, 2, 3])); list(combinations([1, 2, 3], 2)); list(product([0, 1], repeat=2))

@lru_cache(maxsize=None)
def f(n): return n if n < 2 else f(n - 1) + f(n - 2)   # memo; arguments must be ints/tuples/strings

# --- traps ---
# 1. b = a copies the name, not the list: use a[:] or [row[:] for row in grid].
# 2. Changing a dict or list while looping over it: loop over list(d) instead.
# 3. x in list is O(n); x in set / dict is O(1).
# 4. Python is about 30-50 times slower than C++: over ~10^7 simple steps, switch to C++.
#    Fast: sum, min, max, sorted, ''.join, x in set / dict, d.get, slicing a short list. Slow: your own loops.
#    O(n) each, never in a loop: x in list, a.pop(0) (2e5 of them = 2.3 s: use deque.popleft), a.insert(0, x), a.index(x), s += c on a long string.
#    Read fast: import sys; input = sys.stdin.readline. Print once: print('\n'.join(map(str, out))).
# 5. Recursion deeper than ~1000 crashes without setrecursionlimit; deep recursion is slow.

if __name__ == '__main__':
    assert got == 0 and d['y'] == 1 and 'x' not in d and d['lst'] == [3]
    assert byval[0] == ('x', 6) and cnt['a'] == 1 and g[1] == [2] and c[1] == 2 and c.most_common(1) == [(1, 2)]
    assert pos == {7: 0, 8: 1, 9: 2} and grid == [[0, 0, 0], [0, 0, 0]] and pre[-1] == tot
    assert (7 // 2, -7 // 2, -7 % 3, divmod(7, 2)) == (3, -4, 2, (3, 1))
    assert pow(2, 10, 1000) == 24 and pow(3, -1, 7) == 5 and math.isqrt(17) == 4 and math.comb(5, 2) == 10
    assert small == 2 and big == 7 and int('101', 2) == 5 and bin(5)[2:] == '101' and bin(5).count('1') == 2 and best == 'y'
    assert s.find('z') == -1 and s[::-1] == 'acba' and t == 'abcd' and f(30) == 832040
    assert pairs == [(1, 'z'), (2, 'b')] and list(q) == [1] and bisect.bisect_left([1, 2, 3], 2) == 1
    print('ok')
