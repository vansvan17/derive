# ---------- PYTHON STARTER (type this first; everything goes inside solve) ----------
import sys, math, heapq, bisect
from collections import defaultdict, Counter, deque
from itertools import accumulate, permutations, combinations
from functools import lru_cache
input = sys.stdin.readline               # fast input; a line read as a string keeps its '\n': use input().strip()
INF = 10 ** 18
MOD = 10 ** 9 + 7
TESTCASES = True                         # False when the input has no t

def ints(): return list(map(int, input().split()))      # n, k = ints()   a = ints()

def first_true(lo, hi, f):               # smallest x in [lo, hi] with f(x) true (f goes false..false true..true); hi + 1 if none
    hi += 1
    while lo < hi:
        mid = (lo + hi) // 2
        if f(mid): hi = mid
        else: lo = mid + 1
    return hi

def last_true(lo, hi, f):                # largest x in [lo, hi] with f(x) true (f goes true..true false..false); lo - 1 if none
    lo -= 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if f(mid): lo = mid
        else: hi = mid - 1
    return lo

def solve():
    n = int(input())
    a = ints()
    return sum(a)                        # return the answer: a number, 'Yes' / 'No', or ' '.join(map(str, lst)) for a list

def main():
    t = int(input()) if TESTCASES else 1
    out = []
    for _ in range(t):
        out.append(str(solve()))
    print('\n'.join(out))                # one print at the end. Interactive: print(x, flush=True) inside solve instead

main()
# Deep recursion (DFS on 2e5 nodes): replace the line "main()" by these three lines
# import threading
# sys.setrecursionlimit(1 << 20); threading.stack_size(1 << 27)
# threading.Thread(target=main).start()
