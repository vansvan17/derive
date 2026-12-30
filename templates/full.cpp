// =====================================================================
// Contest template, A to Z. Copy the whole file, delete what you don't use.
// Sections: 1 basics  2 mod maths (power, inverse, nCr, mint)  3 primes and divisors  4 gcd tools
//           4b counting (Pascal, big n, Lucas, Catalan, Stirling, IE, ...)
//           4c contribution (how often each piece is counted: subarrays, subsets, pairs, permutations, trees)
//           4d number facts (Fibonacci, primes: counts, gaps, most divisors; coins; sums)
//           4e probability and expected value
//           5 big primes  6 bits  7 prefix sums  8 binary search
//           9 sparse table  10 Fenwick  11 Mo's order
//           12 strings (KMP, Z, Manacher, hash, KMP automaton, smallest rotation, 2D hash, 2D matching)
//           12b suffix array, tries, Aho-Corasick
//           13 matrix power  13b NTT, Gauss, xor basis  14 hashing and random
//           14b graphs  14c trees and LCA  14d segment trees  14e max flow
//           14f SCC, bridges, 2-SAT, MST, Floyd, Bellman-Ford, Euler path
//           14g Euler tour, small-to-large, centroid, HLD  14h min cost flow
//           16 geometry  17 dp helpers (window, LIS, Li Chao, digit DP)
//           18 misc (ternary search, Grundy, ordered set)
//           19 debugging and precision (compile lines, long double, dbg)  19b stress testing  19c generators
//           20 time and memory (what is O(1) / O(log n) / O(n), measured timings, sizes)
//           21 mex, games, invariants, build-it patterns, greedy shapes, when stuck  15 main (last)
// =====================================================================
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using ull = unsigned long long;
using pii = pair<int, int>;
using pll = pair<ll, ll>;
#define all(x) (x).begin(), (x).end()
const ll INF = 4e18;

// ---------------- 2. mod maths -------------------------------------
const ll MOD = 998244353;   // or 1000000007

// a^e mod m, by squaring
// USE WHEN: a^b with a huge b, or any answer 'modulo p' that needs a power
ll power(ll a, ll e, ll m = MOD) {
    ll r = 1; a %= m; if (a < 0) a += m;
    while (e > 0) { if (e & 1) r = r * a % m; a = a * a % m; e >>= 1; }
    return r;
}
// inverse mod a PRIME m (Fermat)
// USE WHEN: you must DIVIDE under a prime modulus (a probability p/q mod M, nCr)
ll inv(ll a, ll m = MOD) { return power(a, m - 2, m); }

// factorials up to N for nCr; call initFact(n) once
vector<ll> fct, ifct;
// USE WHEN: many nCr or n! values mod a prime, n up to about 1e7
void initFact(int n) {
    fct.assign(n + 1, 1); ifct.assign(n + 1, 1);
    for (int i = 1; i <= n; i++) fct[i] = fct[i - 1] * i % MOD;
    ifct[n] = inv(fct[n]);
    for (int i = n; i > 0; i--) ifct[i - 1] = ifct[i] * i % MOD;
}
ll C(int n, int k) {                 // n choose k, 0 if out of range
    if (k < 0 || k > n || n < 0) return 0;
    return fct[n] * ifct[k] % MOD * ifct[n - k] % MOD;
}
ll starsBars(int n, int k) { return C(n + k - 1, k - 1); }  // n identical into k boxes

// mint: a number that keeps itself mod M (same use as AtCoder's modint). Write the formula as if there were no modulus.
//   mint a = 5, b = -3;       any ll goes in, negatives too (b is M - 3)
//   a + b, a - b, a * b, a / b, -a, a += b, a *= b ...     a / b needs M prime and b != 0
//   a.pow(e)  a.inv()  a.val() (back to ll, 0..M-1)  cout << a  cin >> a  a == b
//   vector<mint> dp(n + 1);  dp[0] = 1;       starts as 0, no "% MOD" anywhere
//   initMint(n) once, then nCr(n, k) (0 when k < 0 or k > n), fa[n] = n!, ifa[n] = 1 / n!
// Traps: no < or > on mint (the values are remainders). Reduce exponents as ll, not as mint (e in a.pow(e) is a plain ll).
//   Keep counts, indices and loop variables as int / ll; only the ANSWER is a mint. Two moduli: modint<1000000007> as well.
// USE WHEN: the statement says "print the answer modulo 998244353 / 1e9+7" and the formula has many + - * /
template <ll M> struct modint {
    ll v;
    modint(ll x = 0) : v(x % M) { if (v < 0) v += M; }
    ll val() const { return v; }
    modint& operator+=(modint o) { if ((v += o.v) >= M) v -= M; return *this; }
    modint& operator-=(modint o) { if ((v -= o.v) < 0) v += M; return *this; }
    modint& operator*=(modint o) { v = v * o.v % M; return *this; }
    modint& operator/=(modint o) { return *this *= o.inv(); }
    modint pow(ll e) const { modint r = 1, a = *this; while (e > 0) { if (e & 1) r *= a; a *= a; e >>= 1; } return r; }
    modint inv() const { return pow(M - 2); }
    modint operator-() const { return modint(-v); }
    friend modint operator+(modint a, modint b) { return a += b; }
    friend modint operator-(modint a, modint b) { return a -= b; }
    friend modint operator*(modint a, modint b) { return a *= b; }
    friend modint operator/(modint a, modint b) { return a /= b; }
    friend bool operator==(modint a, modint b) { return a.v == b.v; }
    friend bool operator!=(modint a, modint b) { return a.v != b.v; }
    friend ostream& operator<<(ostream& os, modint a) { return os << a.v; }
    friend istream& operator>>(istream& is, modint& a) { ll x; is >> x; a = modint(x); return is; }
};
using mint = modint<MOD>;
vector<mint> fa, ifa;
void initMint(int n) {
    fa.assign(n + 1, 1); ifa.assign(n + 1, 1);
    for (int i = 1; i <= n; i++) fa[i] = fa[i - 1] * i;
    ifa[n] = fa[n].inv();
    for (int i = n; i > 0; i--) ifa[i - 1] = ifa[i] * i;
}
mint nCr(int n, int k) { return k < 0 || k > n ? mint(0) : fa[n] * ifa[k] * ifa[n - k]; }

// ---------------- 3. primes and divisors ---------------------------
// spf[x] = smallest prime factor of x, for x <= n; primes = all primes <= n
vector<int> spf, primes;
// USE WHEN: many numbers up to about 1e7 need 'is it prime' or their smallest prime factor
void sieve(int n) {
    spf.assign(n + 1, 0);
    for (int i = 2; i <= n; i++) {
        if (spf[i] == 0) { spf[i] = i; primes.push_back(i); }
        for (int p : primes) {
            if (p > spf[i] || (ll)i * p > n) break;
            spf[i * p] = p;
        }
    }
}
// prime factorisation of x <= n using spf: {prime, exponent}
// USE WHEN: factorise MANY numbers, each <= 1e7
vector<pii> factorSpf(int x) {
    vector<pii> f;
    while (x > 1) { int p = spf[x], e = 0; while (x % p == 0) { x /= p; e++; } f.push_back({p, e}); }
    return f;
}
// factorisation of any x up to ~1e12 by trial division to sqrt(x)
// USE WHEN: factorise ONE or a few numbers up to 1e12
vector<pll> factorTrial(ll x) {
    vector<pll> f;
    for (ll p = 2; p * p <= x; p++)
        if (x % p == 0) { ll e = 0; while (x % p == 0) { x /= p; e++; } f.push_back({p, e}); }
    if (x > 1) f.push_back({x, 1});
    return f;
}
// all divisors of x, unsorted, in O(sqrt x)
// USE WHEN: loop over the divisors of one number
vector<ll> divisors(ll x) {
    vector<ll> d;
    for (ll i = 1; i * i <= x; i++) if (x % i == 0) { d.push_back(i); if (i != x / i) d.push_back(x / i); }
    return d;
}
// Euler phi of x (how many 1..x are coprime to x)
// USE WHEN: count the numbers coprime to x, or shrink a huge exponent (a^e mod m with gcd(a, m) = 1: use e mod phi(m))
ll phi(ll x) {
    ll r = x;
    for (auto [p, e] : factorTrial(x)) r = r / p * (p - 1);
    return r;
}
// divisor lists for every number up to n (harmonic loop, n log n)
// USE WHEN: every number up to n needs its list of divisors (n <= 1e6)
vector<vector<int>> allDivisors(int n) {
    vector<vector<int>> d(n + 1);
    for (int i = 1; i <= n; i++) for (int j = i; j <= n; j += i) d[j].push_back(i);
    return d;
}

// ---------------- 4. gcd tools -------------------------------------
// extended gcd: returns g = gcd(a, b) and sets x, y with a*x + b*y = g
// USE WHEN: solve a*x + b*y = c in whole numbers; steps of size a and b that must meet
ll exgcd(ll a, ll b, ll &x, ll &y) {
    if (b == 0) { x = 1; y = 0; return a; }
    ll x1, y1, g = exgcd(b, a % b, x1, y1);
    x = y1; y = x1 - (a / b) * y1;
    return g;
}
// inverse of a mod m for ANY m with gcd(a, m) = 1; -1 if none
// USE WHEN: divide under a modulus that is NOT prime
ll invAny(ll a, ll m) {
    ll x, y; ll g = exgcd(((a % m) + m) % m, m, x, y);
    if (g != 1) return -1;
    return ((x % m) + m) % m;
}
// CRT: x = r1 mod m1, x = r2 mod m2 -> {x, lcm}, or {-1, -1} if no solution
// USE WHEN: several 'x leaves r mod m' conditions, or cycles of different lengths that must line up
pll crt(ll r1, ll m1, ll r2, ll m2) {
    ll x, y; ll g = exgcd(m1, m2, x, y);
    if ((r2 - r1) % g != 0) return {-1, -1};
    ll l = m1 / g * m2;
    __int128 t = (__int128)(r2 - r1) / g * x % (m2 / g);
    __int128 res = ((__int128)r1 + t * m1) % l;
    if (res < 0) res += l;
    return {(ll)res, l};
}
ll lcmll(ll a, ll b) { return a / __gcd(a, b) * b; }   // careful: may overflow

// ---------------- 4b. counting -------------------------------------
// (uses MOD, power, inv, initFact/C from section 2)

// nCr with any modulus (prime or not) for small n: Pascal's triangle, O(n^2)
// USE WHEN: nCr with n <= 5000, or the modulus is not prime
vector<vector<ll>> pascal(int n, ll m = MOD) {
    vector<vector<ll>> c(n + 1, vector<ll>(n + 1, 0));
    for (int i = 0; i <= n; i++) { c[i][0] = 1 % m; for (int j = 1; j <= i; j++) c[i][j] = (c[i - 1][j - 1] + c[i - 1][j]) % m; }
    return c;
}
// nCr for huge n (up to 1e18) and small k (up to ~1e6), prime MOD: O(k)
// USE WHEN: nCr with n up to 1e18 but a small k
ll Cbig(ll n, ll k) {
    if (k < 0 || k > n) return 0;
    ll num = 1, den = 1;
    for (ll i = 0; i < k; i++) { num = num * ((n - i) % MOD) % MOD; den = den * ((i + 1) % MOD) % MOD; }
    return num * inv(den) % MOD;
}
// Lucas: nCr mod a SMALL prime p, n and k up to 1e18
// USE WHEN: nCr mod a SMALL prime with huge n ('is C(n, k) odd' is p = 2)
ll Lucas(ll n, ll k, ll p) {
    ll r = 1;
    while (n > 0 || k > 0) {
        ll a = n % p, b = k % p; if (b > a) return 0;
        ll num = 1, den = 1;
        for (ll i = 0; i < b; i++) { num = num * ((a - i) % p) % p; den = den * ((i + 1) % p) % p; }
        r = r * num % p * power(den, p - 2, p) % p;
        n /= p; k /= p;
    }
    return r;
}
// multinomial: arrangements of a word with counts cnt = n! / (c1! c2! ...)
// USE WHEN: count the orders of a word or multiset with repeated items
ll multinomial(const vector<int>& cnt) {
    int n = 0; ll r = 1;
    for (int c : cnt) { n += c; r = r * ifct[c] % MOD; }
    return r * fct[n] % MOD;
}
// Catalan: balanced bracket strings of length 2n, binary trees with n nodes, ...
// USE WHEN: count bracket strings, things that never cross, paths that never go over a line
ll catalan(int n) { return C(2 * n, n) * inv(n + 1) % MOD; }
// paths in a grid from (0,0) to (a,b) moving right/up: C(a+b, a)
// paths that never go above the diagonal (reflection): C(a+b, a) - C(a+b, a+1)
// USE WHEN: count grid paths; one side must never fall behind the other
ll ballot(int a, int b) { return (C(a + b, a) - C(a + b, a + 1) + MOD) % MOD; }  // a rights >= b ups

// derangements: permutations with no fixed point; D[0]=1, D[1]=0, D[n]=(n-1)(D[n-1]+D[n-2])
// USE WHEN: nobody may get their own item back
vector<ll> derangements(int n) {
    vector<ll> d(max<int>(2, n + 1)); d[0] = 1; d[1] = 0;
    for (int i = 2; i <= n; i++) d[i] = (ll)(i - 1) % MOD * ((d[i - 1] + d[i - 2]) % MOD) % MOD;
    return d;
}
// Stirling 2nd kind S[n][k]: split n labelled items into k non-empty unlabelled groups, O(n^2)
// USE WHEN: split n different things into k groups, no group empty
vector<vector<ll>> stirling2(int n) {
    vector<vector<ll>> s(n + 1, vector<ll>(n + 1, 0)); s[0][0] = 1;
    for (int i = 1; i <= n; i++) for (int k = 1; k <= i; k++) s[i][k] = (s[i - 1][k - 1] + (ll)k * s[i - 1][k]) % MOD;
    return s;
}
// onto (surjective) maps from n labelled items onto k labelled boxes, by inclusion-exclusion, O(k log n)
// = k! * S(n, k). Needs initFact(k).
// USE WHEN: give n different things to k boxes, every box used
ll surjections(ll n, int k) {
    ll r = 0;
    for (int j = 0; j <= k; j++) { ll t = C(k, j) * power(k - j, n) % MOD; r = (j & 1) ? (r - t + MOD) % MOD : (r + t) % MOD; }
    return r;
}
// partitions of n into positive parts (order does not matter), O(n^2); p[5] = 7
// USE WHEN: write n as a sum, order ignored
vector<ll> partitions(int n) {
    vector<ll> p(n + 1, 0); p[0] = 1;
    for (int part = 1; part <= n; part++) for (int s = part; s <= n; s++) p[s] = (p[s] + p[s - part]) % MOD;
    return p;
}
// how many of 1..n are coprime to x: inclusion-exclusion over the distinct primes of x
// (pr = distinct primes of x, at most ~15 for x <= 1e18)
// USE WHEN: count the numbers up to n (or in a range) that share no factor with x
ll coprimeUpTo(ll n, const vector<ll>& pr) {
    int k = pr.size(); ll r = 0;
    for (int mask = 0; mask < (1 << k); mask++) {
        ll d = 1; for (int i = 0; i < k; i++) if (mask >> i & 1) d *= pr[i];
        r += (__builtin_popcount(mask) & 1) ? -(n / d) : n / d;
    }
    return r;
}
// exact-gcd counting: cnt[g] = number of PAIRS (i<j) in the array with gcd exactly g.
// first count pairs where g divides both (from multiples), then subtract cnt of 2g, 3g, ...
// freq[v] = how many times v appears, values up to V. O(V log V).
// USE WHEN: count or sum pairs by their gcd, values up to about 1e6
vector<ll> pairsWithGcd(const vector<int>& freq, int V) {
    vector<ll> cnt(V + 1, 0);
    for (int g = V; g >= 1; g--) {
        ll m = 0; for (int v = g; v <= V; v += g) m += freq[v];
        cnt[g] = m * (m - 1) / 2;
        for (int v = 2 * g; v <= V; v += g) cnt[g] -= cnt[v];
    }
    return cnt;
}
// Mobius mu[1..n] (linear sieve). sum over d | x of mu[d] is 1 if x == 1 else 0.
// USE WHEN: count pairs or tuples whose gcd is exactly 1, n up to 1e7
vector<int> mobius(int n) {
    vector<int> mu(n + 1, 0), pr; vector<bool> comp(n + 1, false); mu[1] = 1;
    for (int i = 2; i <= n; i++) {
        if (!comp[i]) { pr.push_back(i); mu[i] = -1; }
        for (int p : pr) { if ((ll)i * p > n) break; comp[i * p] = true; if (i % p == 0) { mu[i * p] = 0; break; } mu[i * p] = -mu[i]; }
    }
    return mu;
}
// Burnside: necklaces of length n with k colours, rotations counted as the same
// = (1/n) * sum over d | n of phi(d) * k^(n/d). Small n version (exact, no mod):
// USE WHEN: count colourings where rotations are the same thing
ll necklaces(ll n, ll k) {
    ll s = 0;
    for (ll i = 0; i < n; i++) { ll c = 1; for (ll j = 0; j < __gcd(i, n); j++) c *= k; s += c; }
    return s / n;
}

// ---------------- 4c. contribution (how often is each piece counted?) ---
// Move: total over many objects = sum over pieces of (piece value) x (objects holding the piece). Pick the piece: element, pair, gap,
//   bit, edge, prefix. Works when the value is a SUM of pieces. max - min: do max and min apart. Positions are 1..n unless it says sorted.
// SUBARRAYS (n(n+1)/2 of them). holding i: i(n-i+1) | of odd length holding i: (i(n-i+1)+1)/2 | of length k holding i: min(i, k, n-i+1, n-k+1) |
//   holding both i < j: i(n-j+1) | holding the gap between i and i+1: i(n-i).
//   sum of all subarray sums = sum a[i] * i(n-i+1) = sum over k = 0..n of P[k] * (2k-n), P = prefix sums with P[0] = 0.
//   sum of (subarray sum)^2 = (n+1) * sum P[k]^2 - (sum P[k])^2, k = 0..n (it is all pairs of prefix sums).
//   sum of subarray min: a[i] * (i-L)(R-i), L = nearest left index with a[L] <= a[i], R = nearest right with a[R] < a[i] (0 and n+1 if none).
//     One side strict, the other not, so ties count once. Max: flip the signs. Sum of (max - min) = the two sums subtracted.
//   sum of number of distinct values = sum (i - prev[i]) * (n-i+1), prev[i] = last earlier index with the same value (0 if none).
//   sum of number of values seen exactly once = sum (i - prev[i]) * (next[i] - i), next[i] = n+1 if none.
//   sum of number of runs (blocks of equal neighbours) = n(n+1)/2 + sum over i with a[i] != a[i+1] of i(n-i).
//   any count of pairs inside (inversions, equal pairs) summed over all subarrays: each good pair i < j counts i(n-j+1) times;
//     sweep j, keep the sum of i over earlier partners (by value: an array or a Fenwick).
//   sum of subarray xor: prefix xors X[0..n]; per bit b: ones * zeros * 2^b, counted among the n+1 prefix values.
//   sum of subarray OR: per bit (n(n+1)/2 - Z) * 2^b, Z = sum over runs of positions without the bit of len(len+1)/2. AND: runs WITH the bit.
//   sum of subarray products: f = a[i] * (1 + f), answer += f (f = sum of products of subarrays ending at i).
// SUBSETS (non-empty). holding x: 2^(n-1) | holding x and y: 2^(n-2) | of size k holding x: C(n-1, k-1).
//   sum of subset sums = S * 2^(n-1) | sum of (subset sum)^2 = 2^(n-2) * (sum a[i]^2 + S^2) | sum of subset products = prod(1 + a[i]) - 1.
//   sorted, 0-indexed: a[k] is the max of 2^k subsets and the min of 2^(n-1-k); of size-m subsets it is the max of C(k, m-1).
//   sum of subset xor = (OR of all) * 2^(n-1) | OR: per bit (2^n - 2^zeros) * 2^b | AND: per bit (2^ones - 1) * 2^b.
//   subsequences: i < j are neighbours in 2^(i-1) * 2^(n-j) of them (nothing in between, anything outside).
//   layer cake (values >= 1): sum of value = sum over t >= 1 of (objects with value >= t); e.g. max >= t in 2^n - 2^(count below t) subsets.
// PAIRS i < j. sum (a[i] + a[j]) = (n-1) S | sum a[i] a[j] = (S^2 - sum a[i]^2) / 2 | sum (a[i] - a[j])^2 = n * sum a[i]^2 - S^2.
//   sorted, 0-indexed: sum |a[i] - a[j]| = sum a[k] * (2k-n+1) = sum over gaps (a[k+1] - a[k]) * (k+1)(n-k-1) | sum max = sum a[k] * k |
//   sum min = sum a[k] * (n-1-k).   per bit (ones, zeros): xor ones*zeros | AND C(ones, 2) | OR C(n, 2) - C(zeros, 2), each times 2^b.
//   sum of gcd(a[i], a[j]) = sum over d of phi(d) * C(c[d], 2), c[d] = how many elements d divides (loop over multiples).
//   triples i < j < k: fix the MIDDLE: (good partners on the left) * (good partners on the right).
// PERMUTATIONS (all n!). a given pair is inverted in half: total inversions n! * n(n-1)/4 | descents n! * (n-1)/2 | fixed points n! |
//   position i holds a record (prefix max) in n!/i: total records = total cycles = n! * (1 + 1/2 + ... + 1/n) |
//   two given values are neighbours in 2 * (n-1)! | sum of i * p[i] over all = n! * (n(n+1)/2)^2 / n.
// TREES. edge with s vertices below it lies on s(n-s) paths: sum of all pairwise distances = sum w * s(n-s) |
//   paths through vertex v (ends count) = C(n, 2) - sum of C(c, 2) over the pieces left when v is removed | sum of depths = sum of subtree sizes - n.
// GRIDS. rectangles holding cell (i, j): i(n-i+1) * j(m-j+1) | all rectangles C(n+1, 2) * C(m+1, 2) | squares: sum over k of (n-k+1)(m-k+1).
// NUMBERS 1..n. d divides floor(n/d) of them: sum of d(k) = sum floor(n/d), sum of sigma(k) = sum d * floor(n/d) |
//   sum of gcd(i, n) for i = 1..n = sum over the divisors d of n of d * phi(n/d) | numbers in 0..n with bit b set: ((n+1) >> (b+1) << b) + max(0, (n+1) % 2^(b+1) - 2^b).

// ---------------- 4d. number facts (Fibonacci, primes, coins, sums) ---
// FIBONACCI (F1 = F2 = 1). F46 = 1836311903 is the last in int, F92 = 7.5e18 the last in ll; first above 1e9 is F45, above 1e18 is F88.
//   Grows x1.618 a step, so anything Fibonacci-like and <= 1e18 has under 90 steps (worst case of Euclid = two neighbours).
//   sum of the first n: F1 + ... + Fn = F(n+2) - 1 (1+1+2+3+5 = 12 = 13 - 1) | sum of their squares: F1^2 + ... + Fn^2 = Fn * F(n+1) (1+1+4+9 = 15 = 3 * 5) |
//   every second one: F1 + F3 + ... + F(2n-1) = F(2n) (1+2+5 = 8) | neighbours: F(n-1) * F(n+1) - Fn^2 is +1 for even n, -1 for odd n (2 * 5 - 3^2 = 1).
//   gcd(Fm, Fn) = F(gcd(m, n)) (gcd(F6, F9) = gcd(8, 34) = 2 = F3) | Fk divides Fn exactly when k divides n (k > 2) | Fn is even exactly when 3 divides n.
//   to get F(n) for n up to 1e18 in O(log n), fast doubling: F(2n) = Fn * (2 F(n+1) - Fn) and F(2n+1) = Fn^2 + F(n+1)^2 |
//   shifting the index: F(m+n) = Fm F(n+1) + F(m-1) Fn.
//   it counts: binary strings of length n with no 11 = F(n+2) | stairs of n with steps 1 or 2 = 2 x n domino tilings = F(n+1).
//   Zeckendorf: every n >= 1 is a sum of Fibonacci numbers with no two neighbours in exactly one way; greedy (largest first) finds it.
//   mod m it repeats within 6m steps (mod 10: every 60, mod 1e9+7: every 2e9+16).
//   No triangle: sorted sticks with a[i] >= a[i-1] + a[i-2] grow like Fibonacci, so among any 45 sticks <= 1e9 three make a triangle
//     (same trick whenever "no good triple" forces doubling: the answer exists once n is above about 45 or 90, brute force below).
// PRIMES. how many below 1e3: 168 | 1e4: 1229 | 1e5: 9592 | 1e6: 78498 | 1e7: 664579 | 1e8: 5761455 | 1e9: 50847534.
//   density: about 1 in ln n: 1 in 14 near 1e6, 1 in 21 near 1e9, 1 in 41 near 1e18. Largest gap between neighbours: 114 below 1e6,
//   282 below 1e9, about 1500 below 1e18: so "nearest prime to x" by trying x, x+1, ... is fast. Always a prime in (n, 2n].
//   handy primes: 1e9+7, 1e9+9, 998244353 = 119 * 2^23 + 1, 999999937 (largest below 1e9), 1e6+3, 2^31 - 1, 2^61 - 1, 1e18 - 11, 1e18 + 3.
//   most distinct primes: 7 up to 1e6 (510510), 9 up to 1e9 (223092870), 15 up to 1e18. Most divisors: 128 up to 1e5 (83160),
//   240 up to 1e6 (720720), 1344 up to 1e9 (735134400), 6720 up to 1e12, 103680 up to 1e18. Rule of thumb: at most about the cube root of n.
//   every prime > 3 is 6k - 1 or 6k + 1. Wilson: (p-1)! = -1 mod p. Power of p in n! = n/p + n/p^2 + ... (zeros at the end of n!: p = 5).
//   fewest primes that add up to n: 1 if n is prime; 2 if n is even (n >= 4) or n - 2 is prime; else 3. (Goldbach, checked up to 4e18.)
//   squares: x^2 mod 4 is 0 or 1, mod 3 is 0 or 1, mod 8 is 0, 1 or 4. Only squares have an odd number of divisors.
//   n = a^2 + b^2 exactly when every prime that is 3 mod 4 has an even power in n. Four squares always suffice; three fail only for 4^a (8b + 7).
//   gcd(a^m - 1, a^n - 1) = a^gcd(m, n) - 1 | lcm(1..22) = 2.3e8 is the last below 1e9, lcm(1..42) = 2.2e17 the last below 1e18:
//     "divisible by all of 1..k" forces k <= 42. | 12! = 4.8e8 last in int, 20! = 2.4e18 last in ll.
// COINS (chicken nugget). Two coins a, b with gcd 1: the largest amount you CANNOT pay is ab - a - b; exactly (a-1)(b-1)/2 amounts cannot
//   be paid; for 0 <= x <= ab - a - b exactly one of x and ab - a - b - x can. gcd g > 1: only multiples of g, divide through first.
//   ax + by = c with any integers x, y: solvable exactly when gcd(a, b) divides c. Three or more coins: no formula;
//   dp up to the bound, or shortest path over remainders mod the smallest coin (dist[r] = smallest payable amount that is r mod a).
// SUMS. 1 + ... + n = n(n+1)/2 | squares n(n+1)(2n+1)/6 | cubes (n(n+1)/2)^2 | first n odd numbers n^2 | sum of i * 2^i (i = 1..n) = (n-1) 2^(n+1) + 2 |
//   1 + 1/2 + ... + 1/n is about ln n + 0.58 (14.4 at 1e6) | subsets of even size = subsets of odd size = 2^(n-1).

// ---------------- 4e. probability and expected value ----------------
// ANSWER MOD P: a probability a/b is printed as a * inv(b) % MOD. 1/2 is (MOD + 1) / 2. Never divide in doubles first.
//   "sum of f over all n! permutations" = n! * (expected f), and the same for all 2^n subsets: count by expectation, then multiply.
// LINEARITY: E[X + Y] = E[X] + E[Y] ALWAYS, even when X and Y depend on each other. E[XY] = E[X] E[Y] only when independent.
//   So: expected COUNT of things = sum over each thing of P(that thing happens). Split the answer into yes/no pieces and add.
// RANDOM PERMUTATION of n (each pair, each position, each order is equally likely):
//   P(i comes before j) = 1/2 | P(i is the first among a fixed set of k elements) = 1/k | P(position j holds value v) = 1/n.
//   expected fixed points = 1 | expected inversions = n(n-1)/4 | expected descents = (n-1)/2.
//   expected prefix maxima ("new records") = expected number of cycles = H(n) = 1 + 1/2 + ... + 1/n.
//   expected inner peaks (bigger than both neighbours) = (n-2)/3.
// H(n) is about ln(n) + 0.5772: H(2e5) = 12.8, H(1e6) = 14.4, H(1e9) = 21.3.
// REPEAT UNTIL SUCCESS: success chance p each try, expected tries = 1/p.
//   collect all n coupons (each draw uniform): n * H(n) draws; with j already owned the next new one takes n/(n-j).
//   k heads in a row, fair coin: 2^(k+1) - 2 flips (2, 6, 14, 30); heads chance p: (1 - p^k) / (p^k (1 - p)).
// k DRAWS FROM 1..n, uniform, repeats allowed:
//   expected distinct values = n (1 - (1 - 1/n)^k) | expected maximum = n - sum over j = 1..n-1 of (j/n)^k.
//   P(all different) = n(n-1)...(n-k+1) / n^k. First repeat comes after about 1.25 sqrt(n) draws; a repeat is 50% likely after
//   1.18 sqrt(n) draws: 23 for 365, about 37000 for 1e9+7 (so one hash mod 1e9+7 breaks with 1e5 strings: use two mods or mod 2^61).
// k DIFFERENT values from 1..n: expected smallest = (n+1)/(k+1), expected largest = k(n+1)/(k+1).
// REAL NUMBERS in [0, 1]: expected smallest of k = 1/(k+1), largest = k/(k+1); expected distance between two points = 1/3.
// E[X] FROM TAILS: for X = 0, 1, 2, ...  E[X] = P(X >= 1) + P(X >= 2) + ...  (use it for "expected maximum", "expected time until").
// n TRIES, each succeeds with chance p: P(exactly k) = C(n, k) p^k (1-p)^(n-k), mean n p, variance n p (1-p).
//   variance = E[X^2] - E[X]^2; variances of INDEPENDENT things add.
//   each element kept with chance 1/2: expected sum = total / 2, variance = (sum of squares) / 4.
// CONDITIONAL: P(A given B) = P(A and B) / P(B). "Given that ..." = count only the worlds where B holds.
// EXPECTED STEPS DP: go BACKWARDS from the finish. E[finish] = 0, E[s] = 1 + sum of p(s -> t) * E[t].
//   a move can stay in s with chance q: E[s] = (1 + sum over the other t of p(s -> t) E[t]) / (1 - q).
//   states form a cycle (can fall back to the start): write every E[s] = a[s] + b[s] * E[start], push through, solve one equation.
//   Probability dp goes FORWARDS (p[next] += p[s] * chance); expected value dp goes backwards.
// RANDOM WALK on 0..n, start at i, stop at 0 or n. Fair: P(end at n) = i/n, expected steps = i(n-i).
//   up with chance p, down q = 1-p, r = q/p: P(end at n) = (1 - r^i) / (1 - r^n), expected steps = (i - n * P(end at n)) / (q - p).
//   fair walk with a wall at 0 (from 0 it must step to 1): expected steps from 0 to n = n^2.
// TREE, keep picking a random remaining node and deleting its whole subtree: expected picks = sum over nodes of 1 / depth (root = 1),
//   because a node is picked itself exactly when it comes before all its ancestors: the "first among k" fact.
// ---------------- 5. big primes (64-bit Miller-Rabin) -------------
ull mulmod(ull a, ull b, ull m) { return (unsigned __int128)a * b % m; }
ull powmod(ull a, ull e, ull m) {
    ull r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; }
    return r;
}
// USE WHEN: is one number up to 1e18 prime
bool isPrime(ull n) {                   // exact for every 64-bit n
    if (n < 2) return false;
    for (ull p : {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}) if (n % p == 0) return n == p;
    ull d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    for (ull a : {2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {
        ull x = powmod(a % n, d, n);
        if (x == 0 || x == 1 || x == n - 1) continue;
        bool comp = true;
        for (int i = 1; i < s && comp; i++) { x = mulmod(x, x, n); if (x == n - 1) comp = false; }
        if (comp) return false;
    }
    return true;
}

// ---------------- 6. bits ------------------------------------------
// Bit i of x, i = 0 is the lowest. Write 1LL << i once i can reach 31.
//   read:   (x >> i) & 1          set:    x |= 1LL << i
//   clear:  x &= ~(1LL << i)      toggle: x ^= 1LL << i
//   force bit i to v (0 or 1):    x = (x & ~(1LL << i)) | ((ll)v << i)
// low k bits all on: (1LL << k) - 1;  keep only the low k bits: x & ((1LL << k) - 1)
// lowest set bit as a value: x & -x;  delete it: x &= x - 1
// power of two: x > 0 && (x & (x - 1)) == 0
// popcount: __builtin_popcountll(x);  parity of popcount: __builtin_parityll(x)
// index of lowest set bit: __builtin_ctzll(x)   (x > 0)
// index of highest set bit = floor(log2 x): 63 - __builtin_clzll(x)  (x > 0)
// smallest power of two >= x: x <= 1 ? 1 : 1LL << (64 - __builtin_clzll(x - 1))
// walk the set bits: for (ll t = x; t; t &= t - 1) { int i = __builtin_ctzll(t); ... }
// Traps: == and < bind tighter than & ^ |, so write (x & 1) == 0.
//   + and - bind tighter than << and >>: 1 << n - 1 is 1 << (n - 1).
//   1 << 31 overflows int. __builtin_popcount (no ll) reads only 32 bits.
// Identities:
//   a + b = (a ^ b) + 2 * (a & b) = (a | b) + (a & b);  a ^ b = (a | b) - (a & b)
//   a + b = 2 * (a | b) - (a ^ b);  a - b = (a & ~b) - (~a & b)
//   a | b = (a ^ b) ^ (a & b);  a ^ b = (a & ~b) | (~a & b);  (a ^ b) ^ (b ^ c) = a ^ c
//   ~x = -x - 1;  ~(a & b) = ~a | ~b;  ~(a | b) = ~a & ~b
//   a & (b ^ c) = (a & b) ^ (a & c);  a & (b | c) = (a & b) | (a & c);  a | (b & c) = (a | b) & (a | c)
//   x ^ y = z  <=>  x = y ^ z;  a & b <= min(a, b);  a | b >= max(a, b)
//   |a - b| <= a ^ b <= a | b <= a + b;  gcd(a, b) <= a ^ b when a != b
//   a & b == 0  <=>  a + b == (a ^ b)  <=>  a + b == (a | b)
//   x << k = x * 2^k;  x >> k = floor(x / 2^k);  x & (2^k - 1) = x % 2^k   (x >= 0)
//   (a + b) & 1 = (a ^ b) & 1: sum and xor have the same parity
//   popcount(a ^ b) = popcount(a) + popcount(b) - 2 * popcount(a & b)
//   popcount(a | b) = popcount(a) + popcount(b) - popcount(a & b)
//   x | (x + 1) turns on the lowest 0 bit;  x & (x + 1) turns off the trailing 1s
//   x ^ (x - 1) = lowest set bit and everything below it;  ~x & (x + 1) = lowest 0 bit as a value
//   a + b = s and a ^ b = x has a solution (a, b >= 0)  <=>  s >= x, s - x even, ((s - x) / 2 & x) == 0;
//   then a & b = (s - x) / 2 and there are 2^popcount(x) ordered pairs
//   AND of l..r = common top bits of l and r, zeros below;  OR of l..r = same top bits, ones below
//   xor of l..r = f(r) ^ f(l - 1) with f(n) = xor of 0..n
//   smallest a[i] ^ a[j] over all pairs is between neighbours after sorting
//   C(n, k) is odd  <=>  (n & k) == k
//   xor of 0..n by n % 4:  0 -> n,  1 -> 1,  2 -> n + 1,  3 -> 0
//   xor of a[l..r] = p[r+1] ^ p[l] with p[i+1] = p[i] ^ a[i]
//   fixed left end, growing right end: AND only loses bits, OR only gains,
//   so each takes at most about 60 different values.
//   bit by bit: sum of a[i] ^ a[j] over pairs i < j = sum over b of (ones_b * zeros_b) << b
// Masks as sets: union a | b, common a & b, a without b: a & ~b,
//   a inside b: (a & b) == a,  all n items: (1 << n) - 1
// every submask of mask (including mask, excluding 0):
//   for (int s = mask; s > 0; s = (s - 1) & mask) { ... }
// every mask's submasks over all masks costs 3^k in total.
// every supermask of mask inside full = (1 << n) - 1:
//   for (int s = mask; s <= full; s = (s + 1) | mask) { ... }
// every mask of n bits with exactly k on (1 <= k <= n), increasing:
//   for (ll s = (1LL << k) - 1; s < (1LL << n);) {
//       ...; ll c = s & -s, r = s + c; s = (((r ^ s) >> 2) / c) | r; }
// Gray code: g(i) = i ^ (i >> 1); g(i) and g(i + 1) differ in exactly one bit.
// bitset<N> b: b[i], b.set(i), b.reset(i), b.flip(i), b.count(), b.any(), b.none(),
//   b << k, b >> k, b & c, b | c, b ^ c, b._Find_first(), b._Find_next(i)  (N when none)
// SOS: f[mask] = sum of a[sub] over all submasks sub of mask, k bits
// USE WHEN: for every mask you need a total over all its submasks (or supermasks)
vector<ll> sos(vector<ll> a, int k) {
    for (int b = 0; b < k; b++)
        for (int m = 0; m < (1 << k); m++)
            if (m >> b & 1) a[m] += a[m ^ (1 << b)];
    return a;
}

// ---------------- 7. prefix sums -----------------------------------
// 1D: p[i] = a[0] + ... + a[i-1]; sum of a[l..r] (0-indexed, inclusive) = p[r+1] - p[l]
// USE WHEN: many range sums on an array that does not change
vector<ll> prefix(const vector<ll> &a) {
    vector<ll> p(a.size() + 1, 0);
    for (size_t i = 0; i < a.size(); i++) p[i + 1] = p[i] + a[i];
    return p;
}
// 2D: P[i][j] = sum of the top-left i x j block
// USE WHEN: many rectangle sums on a grid that does not change
struct Prefix2D {
    vector<vector<ll>> P;
    Prefix2D(const vector<vector<ll>> &g) {
        int n = g.size(), m = n ? g[0].size() : 0;
        P.assign(n + 1, vector<ll>(m + 1, 0));
        for (int i = 0; i < n; i++) for (int j = 0; j < m; j++)
            P[i + 1][j + 1] = g[i][j] + P[i][j + 1] + P[i + 1][j] - P[i][j];
    }
    // sum of rows r1..r2, columns c1..c2 (0-indexed, inclusive)
    ll sum(int r1, int c1, int r2, int c2) { return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]; }
};
// difference array: add v to a[l..r] by d[l] += v, d[r+1] -= v; then a = running sum of d

// ---------------- 8. binary search on the answer -------------------
// smallest x in [lo, hi] with ok(x) true, ok must be false...false true...true; returns hi+1 if none
// USE WHEN: 'smallest x such that ...' or 'largest x such that ...' where bigger x only makes it easier
template <class F> ll firstTrue(ll lo, ll hi, F ok) {
    hi++;
    while (lo < hi) { ll mid = lo + (hi - lo) / 2; if (ok(mid)) hi = mid; else lo = mid + 1; }
    return lo;
}
// largest x with ok(x) true when ok is true...true false...false: firstTrue(lo, hi, !ok) - 1

// ---------------- 9. sparse table (min, max, gcd: O(1) query) ------
// USE WHEN: many range min / max / gcd questions, the array never changes
struct Sparse {
    vector<vector<ll>> t;
    static ll op(ll a, ll b) { return min(a, b); }   // change to max or __gcd
    Sparse(const vector<ll> &a) {
        int n = a.size(), K = 1;
        while ((1 << K) <= n) K++;
        t.assign(K, a);
        for (int k = 1; k < K; k++)
            for (int i = 0; i + (1 << k) <= n; i++)
                t[k][i] = op(t[k - 1][i], t[k - 1][i + (1 << (k - 1))]);
    }
    ll query(int l, int r) {                         // 0-indexed, inclusive, l <= r
        int k = 31 - __builtin_clz(r - l + 1);
        return op(t[k][l], t[k][r - (1 << k) + 1]);
    }
};

// ---------------- 10. Fenwick tree (point add, prefix sum) ---------
// USE WHEN: prefix sums while single values change; inversions; 'how many smaller so far'
struct Fenwick {
    int n; vector<ll> t;
    Fenwick(int n) : n(n), t(n + 1, 0) {}
    void add(int i, ll v) { for (i++; i <= n; i += i & -i) t[i] += v; }      // 0-indexed
    ll pre(int i) { ll s = 0; for (i++; i > 0; i -= i & -i) s += t[i]; return s; } // a[0..i]
    ll sum(int l, int r) { return l > r ? 0 : pre(r) - (l ? pre(l - 1) : 0); }
};

// ---------------- 11. Mo's order (offline range queries) -----------
// queries {l, r, id}, 0-indexed inclusive. Fill add(i) / remove(i) / answer().
// Total moves about n * sqrt(q).
// USE WHEN: offline range questions where adding or removing ONE element is easy (distinct values, most common value)
template <class Add, class Rem, class Ans>
vector<ll> mo(int n, vector<array<int, 3>> qs, Add add, Rem rem, Ans ans) {
    int B = max<int>(1, n / sqrt(max<size_t>(1, qs.size())));
    sort(all(qs), [&](auto &a, auto &b) {
        if (a[0] / B != b[0] / B) return a[0] < b[0];
        return (a[0] / B) & 1 ? a[1] > b[1] : a[1] < b[1];
    });
    vector<ll> res(qs.size());
    int L = 0, R = -1;
    for (auto [l, r, id] : qs) {
        while (R < r) add(++R);
        while (L > l) add(--L);
        while (R > r) rem(R--);
        while (L < l) rem(L++);
        res[id] = ans();
    }
    return res;
}

// ---------------- 12. strings --------------------------------------
// prefix function: pi[i] = longest proper border of s[0..i]
// (works on a string or on a vector<int>: the 2D matcher below needs the vector form)
// USE WHEN: borders and periods of a string, the longest prefix that is also a suffix
template <class S> vector<int> prefixFunction(const S &s) {
    int n = s.size(); vector<int> pi(n, 0);
    for (int i = 1; i < n; i++) {
        int j = pi[i - 1];
        while (j > 0 && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) j++;
        pi[i] = j;
    }
    return pi;
}
// all start positions of pattern p in text t (KMP via p + '#' + t)
// USE WHEN: every place a pattern occurs in a text
vector<int> findAll(const string &p, const string &t) {
    vector<int> pi = prefixFunction(p + '\1' + t), res;
    int m = p.size();
    for (int i = m + 1; i < (int)pi.size(); i++) if (pi[i] == m) res.push_back(i - 2 * m);
    return res;
}
// Z function: z[i] = longest common prefix of s and s[i..]; z[0] = 0
// USE WHEN: how far each suffix matches the start of the string
vector<int> zFunction(const string &s) {
    int n = s.size(); vector<int> z(n, 0);
    for (int i = 1, l = 0, r = 0; i < n; i++) {
        if (i < r) z[i] = min(r - i, z[i - l]);
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) z[i]++;
        if (i + z[i] > r) { l = i; r = i + z[i]; }
    }
    return z;
}
// Manacher: d1[i] = number of odd palindromes centred at i (radius incl. centre),
//           d2[i] = number of even palindromes centred between i-1 and i
// USE WHEN: count palindromic substrings or find the longest one
pair<vector<int>, vector<int>> manacher(const string &s) {
    int n = s.size(); vector<int> d1(n), d2(n);
    for (int i = 0, l = 0, r = -1; i < n; i++) {
        int k = (i > r) ? 1 : min(d1[l + r - i], r - i + 1);
        while (i - k >= 0 && i + k < n && s[i - k] == s[i + k]) k++;
        d1[i] = k--; if (i + k > r) { l = i - k; r = i + k; }
    }
    for (int i = 0, l = 0, r = -1; i < n; i++) {
        int k = (i > r) ? 0 : min(d2[l + r - i + 1], r - i + 1);
        while (i - k - 1 >= 0 && i + k < n && s[i - k - 1] == s[i + k]) k++;
        d2[i] = k--; if (i + k > r) { l = i - k - 1; r = i + k; }
    }
    return {d1, d2};
}
// polynomial hash mod 2^61 - 1 with a random base: get(l, r) = hash of s[l..r]
// USE WHEN: compare many substrings for equality in O(1) (also palindrome checks, with a reversed copy)
struct Hash {
    static const ull M = (1ULL << 61) - 1;
    static ull mul(ull a, ull b) { unsigned __int128 c = (unsigned __int128)a * b; ull r = (ull)(c & M) + (ull)(c >> 61); return r >= M ? r - M : r; }
    vector<ull> h, pw;
    Hash(const string &s, ull base) {
        int n = s.size(); h.assign(n + 1, 0); pw.assign(n + 1, 1);
        for (int i = 0; i < n; i++) { h[i + 1] = (mul(h[i], base) + (unsigned char)s[i]) % M; pw[i + 1] = mul(pw[i], base); }
    }
    ull get(int l, int r) { ull v = h[r + 1] + M - mul(h[l], pw[r - l + 1]); return v >= M ? v - M : v; }
};

// smallest period of s: p = n - pi[n-1]; s is a whole number of copies of its first p letters iff n % p == 0.
// KMP automaton: aut[j][c] = how many letters of p are matched after reading letter c with j letters matched.
// Use it in a dp over "position in the text you build, matched length j" (count strings that avoid / contain p).
// USE WHEN: a dp that builds a string letter by letter and must contain or avoid a pattern
vector<array<int, 26>> kmpAutomaton(const string &p) {
    int m = p.size(); vector<int> pi = prefixFunction(p); vector<array<int, 26>> aut(m + 1);
    for (int j = 0; j <= m; j++) for (int c = 0; c < 26; c++) {
        if (j < m && p[j] - 'a' == c) aut[j][c] = j + 1;
        else aut[j][c] = j ? aut[pi[j - 1]][c] : 0;
    }
    return aut;
}
// start index of the smallest rotation of s (two pointers, O(n)); rotate(s.begin(), s.begin() + k, s.end()).
// Two strings are rotations of each other iff their smallest rotations are equal.
// USE WHEN: strings on a circle: are two equal up to rotation, smallest rotation
int minRotation(const string &s) {
    int n = s.size(), i = 0, j = 1, k = 0;
    while (i < n && j < n && k < n) {
        char a = s[(i + k) % n], b = s[(j + k) % n];
        if (a == b) { k++; continue; }
        if (a > b) i += k + 1; else j += k + 1;
        if (i == j) j++;
        k = 0;
    }
    return min(i, j);
}
// 2D hash of a grid of characters: get(r1, c1, r2, c2) = hash of the rectangle with those corners (inclusive).
// Two rectangles of the same size are equal iff their hashes are equal (up to a tiny collision chance).
// Pick A and B at random, different, below Hash::M (for example rng() % 1000000007 + 1000 each).
// USE WHEN: compare rectangles of a grid for equality
struct Hash2D {
    vector<vector<ull>> h; vector<ull> pa, pb;
    Hash2D(const vector<string> &g, ull A, ull B) {
        int n = g.size(), m = g[0].size();
        h.assign(n + 1, vector<ull>(m + 1, 0)); pa.assign(n + 1, 1); pb.assign(m + 1, 1);
        for (int i = 0; i < n; i++) pa[i + 1] = Hash::mul(pa[i], A);
        for (int j = 0; j < m; j++) pb[j + 1] = Hash::mul(pb[j], B);
        for (int i = 0; i < n; i++) for (int j = 0; j < m; j++)
            h[i + 1][j + 1] = (Hash::mul(h[i][j + 1], A) + Hash::mul(h[i + 1][j], B) + Hash::M
                               - Hash::mul(Hash::mul(h[i][j], A), B) + (unsigned char)g[i][j]) % Hash::M;
    }
    ull get(int r1, int c1, int r2, int c2) {
        ull x = pa[r2 - r1 + 1], y = pb[c2 - c1 + 1];
        return (h[r2 + 1][c2 + 1] + 2 * Hash::M - Hash::mul(h[r1][c2 + 1], x) - Hash::mul(h[r2 + 1][c1], y)
                + Hash::mul(Hash::mul(h[r1][c1], x), y)) % Hash::M;
    }
};
// 2D pattern matching ("2D KMP"): every top-left corner (row, column) where the a x b pattern p sits in the n x m text t.
//  1. give each pattern row a number, equal rows the same number: the pattern becomes a list `pat` of a numbers;
//  2. for every text row r and column c, cell[r][c] = the number of the pattern row equal to t[r][c..c+b-1], or -1;
//  3. the pattern sits at (r, c) iff going DOWN column c from row r the cells read `pat`: one KMP per column.
// Step 2 uses the row hash (base = a random number below Hash::M). O(n * m + a * b) plus a map lookup per cell.
// USE WHEN: find a small grid inside a big grid
vector<pii> find2D(const vector<string> &p, const vector<string> &t, ull base) {
    int a = p.size(), b = p[0].size(), n = t.size(), m = t[0].size(); vector<pii> res;
    if (a > n || b > m) return res;
    map<ull, int> id; vector<int> pat;
    for (const string &row : p) {
        ull hv = Hash(row, base).get(0, b - 1);
        if (!id.count(hv)) { int k = id.size(); id[hv] = k; }
        pat.push_back(id[hv]);
    }
    vector<vector<int>> cell(n, vector<int>(m - b + 1, -1));
    for (int r = 0; r < n; r++) {
        Hash H(t[r], base);
        for (int c = 0; c + b <= m; c++) { auto it = id.find(H.get(c, c + b - 1)); if (it != id.end()) cell[r][c] = it->second; }
    }
    vector<int> pi = prefixFunction(pat);
    for (int c = 0; c + b <= m; c++)
        for (int r = 0, j = 0; r < n; r++) {
            int x = cell[r][c];
            while (j > 0 && (j == a || x != pat[j])) j = pi[j - 1];
            if (x == pat[j]) j++;
            if (j == a) res.push_back({r - a + 1, c});
        }
    return res;
}

// ---------------- 12b. more strings ---------------------------------
// Suffix array: sa[i] = start of the i-th smallest suffix. O(n log n), prefix doubling + counting sort.
// The string must not contain the character '\1' (used as a sentinel). Uses: count distinct substrings,
// compare any two substrings via LCP + sparse table, find a pattern by binary search on sa.
vector<int> suffixArray(string s) {
    s += '\1'; int n = s.size(), alpha = 256;
    vector<int> p(n), c(n), pn(n), cn(n), cnt(max(alpha, n), 0);
    for (int i = 0; i < n; i++) cnt[(unsigned char)s[i]]++;
    for (int i = 1; i < alpha; i++) cnt[i] += cnt[i - 1];
    for (int i = n - 1; i >= 0; i--) p[--cnt[(unsigned char)s[i]]] = i;
    c[p[0]] = 0; int classes = 1;
    for (int i = 1; i < n; i++) { if (s[p[i]] != s[p[i - 1]]) classes++; c[p[i]] = classes - 1; }
    for (int h = 0; (1 << h) < n; h++) {
        for (int i = 0; i < n; i++) { pn[i] = p[i] - (1 << h); if (pn[i] < 0) pn[i] += n; }
        fill(cnt.begin(), cnt.begin() + classes, 0);
        for (int i = 0; i < n; i++) cnt[c[pn[i]]]++;
        for (int i = 1; i < classes; i++) cnt[i] += cnt[i - 1];
        for (int i = n - 1; i >= 0; i--) p[--cnt[c[pn[i]]]] = pn[i];
        cn[p[0]] = 0; classes = 1;
        for (int i = 1; i < n; i++) {
            pii cur = {c[p[i]], c[(p[i] + (1 << h)) % n]}, prv = {c[p[i - 1]], c[(p[i - 1] + (1 << h)) % n]};
            if (cur != prv) classes++;
            cn[p[i]] = classes - 1;
        }
        c.swap(cn);
    }
    p.erase(p.begin());                     // drop the sentinel suffix
    return p;
}
// LCP array (Kasai), O(n): lcp[i] = longest common prefix of suffixes sa[i] and sa[i+1] (size n - 1).
// Distinct substrings of s = n(n+1)/2 - sum(lcp). LCP of two suffixes = min of lcp over the range between them.
vector<int> lcpArray(const string& s, const vector<int>& sa) {
    int n = s.size(); vector<int> rk(n), lcp(max<int>(0, n - 1));
    for (int i = 0; i < n; i++) rk[sa[i]] = i;
    for (int i = 0, k = 0; i < n; i++) {
        if (rk[i] == n - 1) { k = 0; continue; }
        int j = sa[rk[i] + 1];
        while (i + k < n && j + k < n && s[i + k] == s[j + k]) k++;
        lcp[rk[i]] = k; if (k) k--;
    }
    return lcp;
}
// Trie for lowercase words. insert O(len). countPrefix(p) = how many inserted words start with p,
// countWord(w) = how many times w was inserted. Node 0 is the root.
// USE WHEN: many words and questions about their prefixes
struct Trie {
    vector<array<int, 26>> nx; vector<int> pass, endc;
    Trie() { nx.emplace_back(); pass.push_back(0); endc.push_back(0); }
    void insert(const string& s) {
        int u = 0;
        for (char ch : s) {
            int c = ch - 'a';
            if (!nx[u][c]) { int id = nx.size(); nx.emplace_back(); pass.push_back(0); endc.push_back(0); nx[u][c] = id; }
            u = nx[u][c]; pass[u]++;
        }
        endc[u]++;
    }
    int walk(const string& s) const { int u = 0; for (char ch : s) { u = nx[u][ch - 'a']; if (!u) return 0; } return u; }
    int countPrefix(const string& p) const { int u = walk(p); return u ? pass[u] : 0; }   // empty p: use size yourself
    int countWord(const string& w) const { int u = walk(w); return u ? endc[u] : 0; }
};
// Binary trie over B-bit numbers: insert x, and for a query x find the stored y that maximises x ^ y.
// B = 30 for values < 2^30; use B = 60 for long long values. O(B) per operation.
// USE WHEN: largest (or smallest) xor of x with one of many stored numbers
struct XorTrie {
    int B; vector<array<int, 2>> nx;
    XorTrie(int B = 30) : B(B), nx(1, array<int, 2>{0, 0}) {}
    void insert(ll x) {
        int u = 0;
        for (int b = B - 1; b >= 0; b--) {
            int c = x >> b & 1;
            if (!nx[u][c]) { int id = nx.size(); nx.push_back({0, 0}); nx[u][c] = id; }
            u = nx[u][c];
        }
    }
    ll maxXor(ll x) const {                  // the largest x ^ y over stored y; trie must not be empty
        int u = 0; ll r = 0;
        for (int b = B - 1; b >= 0; b--) {
            int c = x >> b & 1;
            if (nx[u][c ^ 1]) { r |= 1LL << b; u = nx[u][c ^ 1]; } else u = nx[u][c];
        }
        return r;
    }
};
// largest a[i] ^ a[j] over all pairs (i may equal j), values < 2^30. O(n * 30)
// USE WHEN: largest xor of two elements; with prefix xors: the subarray with the largest xor
ll maxXorPair(const vector<ll>& a) {
    XorTrie t; ll best = 0;
    for (ll x : a) { t.insert(x); best = max(best, t.maxXor(x)); }
    return best;
}
// Aho-Corasick: many patterns against one text at once. Lowercase letters.
// add(p) for every pattern, then build() once. count(text) = total occurrences of all patterns
// (overlaps counted, a pattern added twice counts twice). O(total pattern length + text length).
// hit[state] = number of patterns that end at this state or at any suffix-link ancestor of it.
struct AhoCorasick {
    vector<array<int, 26>> go; vector<int> link, hit;
    AhoCorasick() { newNode(); }
    int newNode() { array<int, 26> a; a.fill(-1); go.push_back(a); link.push_back(0); hit.push_back(0); return go.size() - 1; }
    void add(const string& s) {
        int u = 0;
        for (char ch : s) { int c = ch - 'a'; if (go[u][c] < 0) { int id = newNode(); go[u][c] = id; } u = go[u][c]; }
        hit[u]++;
    }
    void build() {
        queue<int> q;
        for (int c = 0; c < 26; c++) { if (go[0][c] < 0) go[0][c] = 0; else { link[go[0][c]] = 0; q.push(go[0][c]); } }
        while (!q.empty()) {
            int u = q.front(); q.pop(); hit[u] += hit[link[u]];
            for (int c = 0; c < 26; c++) {
                int v = go[u][c];
                if (v < 0) go[u][c] = go[link[u]][c];
                else { link[v] = go[link[u]][c]; q.push(v); }
            }
        }
    }
    ll count(const string& t) const { ll r = 0; int u = 0; for (char ch : t) { u = go[u][ch - 'a']; r += hit[u]; } return r; }
};
// ---------------- 13. matrix power (linear recurrences) ------------
using Mat = vector<vector<ll>>;
// USE WHEN: a linear recurrence with n up to 1e18; count walks of exactly k steps in a small graph
Mat mulMat(const Mat &A, const Mat &B) {
    int n = A.size(), m = B[0].size(), k = B.size();
    Mat C(n, vector<ll>(m, 0));
    for (int i = 0; i < n; i++) for (int t = 0; t < k; t++) if (A[i][t])
        for (int j = 0; j < m; j++) C[i][j] = (C[i][j] + A[i][t] * B[t][j]) % MOD;
    return C;
}
Mat powMat(Mat A, ll e) {
    int n = A.size(); Mat R(n, vector<ll>(n, 0));
    for (int i = 0; i < n; i++) R[i][i] = 1;
    while (e) { if (e & 1) R = mulMat(R, A); A = mulMat(A, A); e >>= 1; }
    return R;
}

// ---------------- 13b. algebra --------------------------------------
// NTT: multiply two polynomials mod 998244353 in O(n log n). Always this modulus (it has the right
// root of unity), independent of MOD above. Coefficients may be any ll; they are reduced first.
const ll NTT_MOD = 998244353;
void ntt(vector<ll>& a, bool invert) {          // size must be a power of two
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit; if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        ll w = power(3, (NTT_MOD - 1) / len, NTT_MOD); if (invert) w = power(w, NTT_MOD - 2, NTT_MOD);
        for (int i = 0; i < n; i += len) {
            ll cur = 1;
            for (int j = 0; j < len / 2; j++) {
                ll u = a[i + j], v = a[i + j + len / 2] * cur % NTT_MOD;
                a[i + j] = u + v >= NTT_MOD ? u + v - NTT_MOD : u + v;
                a[i + j + len / 2] = u - v < 0 ? u - v + NTT_MOD : u - v;
                cur = cur * w % NTT_MOD;
            }
        }
    }
    if (invert) { ll ni = power(n, NTT_MOD - 2, NTT_MOD); for (ll& x : a) x = x * ni % NTT_MOD; }
}
// c[k] = sum of a[i] * b[k - i] mod 998244353; result has a.size() + b.size() - 1 entries
vector<ll> convolve(vector<ll> a, vector<ll> b) {
    if (a.empty() || b.empty()) return {};
    int need = a.size() + b.size() - 1, n = 1; while (n < need) n <<= 1;
    for (ll& x : a) x = ((x % NTT_MOD) + NTT_MOD) % NTT_MOD;
    for (ll& x : b) x = ((x % NTT_MOD) + NTT_MOD) % NTT_MOD;
    a.resize(n); b.resize(n); ntt(a, false); ntt(b, false);
    for (int i = 0; i < n; i++) a[i] = a[i] * b[i] % NTT_MOD;
    ntt(a, true); a.resize(need); return a;
}
// Gaussian elimination mod a PRIME p. a is the augmented matrix [A | b], n rows, m + 1 columns.
// Returns the rank of A, or -1 if there is no solution. x gets one solution (free variables = 0);
// if solvable there are p^(m - rank) solutions. For just the rank, pass a zero last column. O(n m min(n,m)).
int gaussMod(vector<vector<ll>> a, vector<ll>& x, ll p = MOD) {
    int n = a.size(), m = a[0].size() - 1, row = 0; vector<int> where(m, -1);
    for (auto& r : a) for (ll& v : r) v = ((v % p) + p) % p;
    for (int col = 0; col < m && row < n; col++) {
        int sel = -1; for (int i = row; i < n; i++) if (a[i][col]) { sel = i; break; }
        if (sel < 0) continue;
        swap(a[sel], a[row]); where[col] = row;
        ll iv = inv(a[row][col], p); for (ll& v : a[row]) v = v * iv % p;
        for (int i = 0; i < n; i++) if (i != row && a[i][col]) {
            ll f = a[i][col];
            for (int j = col; j <= m; j++) a[i][j] = ((a[i][j] - f * a[row][j]) % p + p) % p;
        }
        row++;
    }
    for (int i = row; i < n; i++) if (a[i][m]) return -1;
    x.assign(m, 0); for (int c = 0; c < m; c++) if (where[c] >= 0) x[c] = a[where[c]][m];
    return row;
}
// same over doubles (partial pivoting, eps for "zero"); returns the rank, -1 if no solution
int gaussDouble(vector<vector<double>> a, vector<double>& x) {
    const double eps = 1e-9; int n = a.size(), m = a[0].size() - 1, row = 0; vector<int> where(m, -1);
    for (int col = 0; col < m && row < n; col++) {
        int sel = row; for (int i = row; i < n; i++) if (fabs(a[i][col]) > fabs(a[sel][col])) sel = i;
        if (fabs(a[sel][col]) < eps) continue;
        swap(a[sel], a[row]); where[col] = row;
        for (int i = 0; i < n; i++) if (i != row) {
            double f = a[i][col] / a[row][col];
            for (int j = col; j <= m; j++) a[i][j] -= f * a[row][j];
        }
        row++;
    }
    x.assign(m, 0); for (int c = 0; c < m; c++) if (where[c] >= 0) x[c] = a[where[c]][m] / a[where[c]][c];
    for (int i = row; i < n; i++) if (fabs(a[i][m]) > eps) return -1;
    return row;
}
// XOR basis (linear basis over GF(2)) of numbers < 2^60: insert in O(60).
// insert returns true if x was NEW (not already a xor of earlier numbers).
// Uses: max xor of a subset, "can x be made by xoring some of them", number of distinct xors = 2^cnt.
// USE WHEN: xor of ANY subset: the largest, 'can x be made', how many different values
struct XorBasis {
    ll b[60] = {}; int cnt = 0;
    bool insert(ll x) {
        for (int i = 59; i >= 0; i--) {
            if (!(x >> i & 1)) continue;
            if (!b[i]) { b[i] = x; cnt++; return true; }
            x ^= b[i];
        }
        return false;
    }
    ll maxXor(ll start = 0) const { ll r = start; for (int i = 59; i >= 0; i--) r = max(r, r ^ b[i]); return r; }
    bool canMake(ll x) const {
        for (int i = 59; i >= 0; i--) if (x >> i & 1) { if (!b[i]) return false; x ^= b[i]; }
        return true;
    }
};
// ---------------- 14. hashing and random ---------------------------
mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
// safe hash for unordered_map<ll, int, SafeHash> (stops anti-hash tests)
// USE WHEN: unordered_map with keys that come from the input
struct SafeHash {
    static ull splitmix(ull x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }
    size_t operator()(ull x) const { static const ull R = chrono::steady_clock::now().time_since_epoch().count(); return splitmix(x + R); }
};

// ---------------- 14b. graphs --------------------------------------
// nodes 1..n; undirected: g[u].push_back(v); g[v].push_back(u);
// weighted: vector<vector<pair<int, ll>>> w(n + 1); w[u].push_back({v, c});

// BFS: fewest edges from s to every node; -1 = unreachable. Many starts: push them all with dist 0.
// USE WHEN: fewest moves when every move costs the same
vector<int> bfs(const vector<vector<int>>& g, int s) {
    vector<int> d(g.size(), -1); queue<int> q; d[s] = 0; q.push(s);
    while (!q.empty()) { int u = q.front(); q.pop(); for (int v : g[u]) if (d[v] < 0) { d[v] = d[u] + 1; q.push(v); } }
    return d;
}
// grid BFS: '#' is a wall; returns dist[r][c], -1 = unreachable
// USE WHEN: fewest steps in a grid maze
vector<vector<int>> gridBfs(const vector<string>& a, int sr, int sc) {
    int R = a.size(), Cc = a[0].size(); vector<vector<int>> d(R, vector<int>(Cc, -1));
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    queue<pair<int, int>> q; d[sr][sc] = 0; q.push({sr, sc});
    while (!q.empty()) {
        auto [r, c] = q.front(); q.pop();
        for (int k = 0; k < 4; k++) { int nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < R && nc >= 0 && nc < Cc && a[nr][nc] != '#' && d[nr][nc] < 0) { d[nr][nc] = d[r][c] + 1; q.push({nr, nc}); } }
    }
    return d;
}
// connected components with an explicit stack (no recursion): comp[v] = 0, 1, 2, ...; returns how many
// USE WHEN: how many separate groups; which group is each node in
int components(const vector<vector<int>>& g, vector<int>& comp) {
    int n = g.size() - 1, k = 0; comp.assign(n + 1, -1);
    for (int s = 1; s <= n; s++) if (comp[s] < 0) {
        vector<int> st = {s}; comp[s] = k;
        while (!st.empty()) { int u = st.back(); st.pop_back(); for (int v : g[u]) if (comp[v] < 0) { comp[v] = k; st.push_back(v); } }
        k++;
    }
    return k;
}
// DSU: unite(a, b) returns false if already together (that edge would close a cycle)
// USE WHEN: edges are only ADDED: are two nodes joined, how many groups, would this edge close a cycle (deleting edges: go backwards)
struct DSU {
    vector<int> p, sz;
    DSU(int n) : p(n + 1), sz(n + 1, 1) { iota(p.begin(), p.end(), 0); }
    int find(int x) { while (p[x] != x) x = p[x] = p[p[x]]; return x; }
    bool unite(int a, int b) { a = find(a); b = find(b); if (a == b) return false; if (sz[a] < sz[b]) swap(a, b); p[b] = a; sz[a] += sz[b]; return true; }
    int size(int x) { return sz[find(x)]; }
};
// Dijkstra: weights >= 0; INF = unreachable
// USE WHEN: cheapest route, all costs >= 0
vector<ll> dijkstra(const vector<vector<pair<int, ll>>>& w, int s) {
    vector<ll> d(w.size(), INF); priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> pq;
    d[s] = 0; pq.push({0, s});
    while (!pq.empty()) {
        auto [du, u] = pq.top(); pq.pop();
        if (du != d[u]) continue;                       // a stale entry: u was already settled cheaper
        for (auto [v, c] : w[u]) if (du + c < d[v]) { d[v] = du + c; pq.push({d[v], v}); }
    }
    return d;
}
// 0-1 BFS: weights only 0 or 1; a deque instead of a heap
// USE WHEN: every move costs 0 or 1 (free moves and paid moves)
vector<int> bfs01(const vector<vector<pair<int, int>>>& w, int s) {
    vector<int> d(w.size(), INT_MAX); deque<int> q; d[s] = 0; q.push_back(s);
    while (!q.empty()) {
        int u = q.front(); q.pop_front();
        for (auto [v, c] : w[u]) if (d[u] + c < d[v]) { d[v] = d[u] + c; if (c == 0) q.push_front(v); else q.push_back(v); }
    }
    return d;
}
// topological order of a directed graph (Kahn); fewer than n nodes returned = there is a cycle
// USE WHEN: tasks with 'A before B' rules; dp over a graph with no cycles
vector<int> topo(const vector<vector<int>>& g) {
    int n = g.size() - 1; vector<int> indeg(n + 1, 0), out; queue<int> q;
    for (int u = 1; u <= n; u++) for (int v : g[u]) indeg[v]++;
    for (int u = 1; u <= n; u++) if (!indeg[u]) q.push(u);
    while (!q.empty()) { int u = q.front(); q.pop(); out.push_back(u); for (int v : g[u]) if (--indeg[v] == 0) q.push(v); }
    return out;
}

// ---------------- 14c. trees ---------------------------------------
// root the tree at r: par, depth, and an order where every parent comes before its children.
// children before parents (subtree sums, tree dp): loop the order BACKWARDS.
// parents before children (rerooting, pushing values down): loop it forwards.
// USE WHEN: any tree dp, without recursion
struct Rooted {
    vector<int> par, dep, order;
    Rooted(const vector<vector<int>>& g, int r) : par(g.size(), 0), dep(g.size(), 0) {
        vector<int> st = {r}; par[r] = 0;
        while (!st.empty()) { int u = st.back(); st.pop_back(); order.push_back(u);
            for (int v : g[u]) if (v != par[u]) { par[v] = u; dep[v] = dep[u] + 1; st.push_back(v); } }
    }
};
// example: subtree sizes        for (int i = n - 1; i > 0; i--) sz[T.par[T.order[i]]] += sz[T.order[i]];
// rerooting (sum-combine): down[v] from children (backwards), then for each v != root (forwards):
//   full[v] = down[v] + f(full[p] - f(down[v]))   where f is what one edge lets through
// sum of distances from every node: ans[v] = ans[p] + n - 2 * sz[v]

// LCA by binary lifting: O(n log n) build, O(log n) per query
// USE WHEN: distance between two tree nodes, the k-th ancestor, where two paths meet
struct LCA {
    int LOG; vector<vector<int>> up; vector<int> dep;
    LCA(const vector<vector<int>>& g, int r) {
        int n = g.size() - 1; LOG = 1; while ((1 << LOG) <= n) LOG++;
        Rooted T(g, r); dep = T.dep; up.assign(LOG, vector<int>(n + 1, r));
        for (int v = 1; v <= n; v++) up[0][v] = v == r ? r : T.par[v];
        for (int k = 1; k < LOG; k++) for (int v = 1; v <= n; v++) up[k][v] = up[k - 1][up[k - 1][v]];
    }
    int jump(int v, int k) { for (int b = 0; b < LOG; b++) if (k >> b & 1) v = up[b][v]; return v; }   // k-th ancestor (stops at root)
    int lca(int a, int b) {
        if (dep[a] < dep[b]) swap(a, b);
        a = jump(a, dep[a] - dep[b]); if (a == b) return a;
        for (int k = LOG - 1; k >= 0; k--) if (up[k][a] != up[k][b]) { a = up[k][a]; b = up[k][b]; }
        return up[0][a];
    }
    int dist(int a, int b) { return dep[a] + dep[b] - 2 * dep[lca(a, b)]; }
};

// ---------------- 14d. segment trees -------------------------------
// point set, range query [l, r) 0-indexed. Change op and ID for min / max / gcd.
// USE WHEN: range questions (sum, min, max, gcd) while single values change
struct Seg {
    int n; vector<ll> t;
    static ll op(ll a, ll b) { return a + b; }          // min: return min(a, b);
    static constexpr ll ID = 0;                         // min: INF
    Seg(int n) : n(n), t(2 * n, ID) {}
    void set(int i, ll v) { for (t[i += n] = v; i > 1; i >>= 1) t[i >> 1] = op(t[i & ~1], t[i | 1]); }
    ll query(int l, int r) {                            // op of a[l..r-1]
        ll L = ID, R = ID;
        for (l += n, r += n; l < r; l >>= 1, r >>= 1) { if (l & 1) L = op(L, t[l++]); if (r & 1) R = op(t[--r], R); }
        return op(L, R);
    }
};
// lazy: range add, range sum and range min, on [l, r] 0-indexed inclusive
// USE WHEN: whole ranges get changed AND ranges get asked
struct Lazy {
    int n; vector<ll> sum, mn, add;
    Lazy(int n) : n(n), sum(4 * n, 0), mn(4 * n, 0), add(4 * n, 0) {}
    void apply(int x, int len, ll v) { sum[x] += v * len; mn[x] += v; add[x] += v; }
    void push(int x, int l, int r) {
        if (!add[x]) return; int m = (l + r) / 2;
        apply(2 * x, m - l + 1, add[x]); apply(2 * x + 1, r - m, add[x]); add[x] = 0;
    }
    void update(int ql, int qr, ll v, int x = 1, int l = 0, int r = -1) {
        if (r < 0) r = n - 1;
        if (qr < l || r < ql) return;
        if (ql <= l && r <= qr) { apply(x, r - l + 1, v); return; }
        push(x, l, r); int m = (l + r) / 2;
        update(ql, qr, v, 2 * x, l, m); update(ql, qr, v, 2 * x + 1, m + 1, r);
        sum[x] = sum[2 * x] + sum[2 * x + 1]; mn[x] = min(mn[2 * x], mn[2 * x + 1]);
    }
    pair<ll, ll> query(int ql, int qr, int x = 1, int l = 0, int r = -1) {   // {sum, min}
        if (r < 0) r = n - 1;
        if (qr < l || r < ql) return {0, INF};
        if (ql <= l && r <= qr) return {sum[x], mn[x]};
        push(x, l, r); int m = (l + r) / 2;
        auto a = query(ql, qr, 2 * x, l, m), b = query(ql, qr, 2 * x + 1, m + 1, r);
        return {a.first + b.first, min(a.second, b.second)};
    }
};

// ---------------- 14e. max flow (Dinic) and min cut ------------------
// Max flow = min cut: the most you can push from s to t equals the cheapest
// set of edges whose removal cuts every s->t path. After flow(), the cut is
// every edge from a node with seen[v] (still reachable in the leftover graph)
// to a node without it.
// Typical uses:
//   bipartite matching: s->each left (cap 1), left->right (cap 1), right->t (cap 1)
//   min vertex cover in a bipartite graph = max matching (Konig)
//   a node with capacity c: split it into v_in -> v_out with cap c
//   "pick items, each gives profit, some need others" (closure):
//     answer = sum of positive profits - min cut
// Dinic is O(V^2 E) in theory and much faster in practice; unit
// capacities (matching) run in O(E sqrt V).
// USE WHEN: match or assign things under capacities; cheapest set of edges to cut s from t; bipartite matching
struct Flow {
    struct E { int to; ll cap; };
    vector<E> e; vector<vector<int>> g; vector<int> lvl, it;
    Flow(int n) : g(n), lvl(n), it(n) {}
    int add(int a, int b, ll c) {            // returns the edge id; e[id].cap is what is left
        g[a].push_back(e.size()); e.push_back({b, c});
        g[b].push_back(e.size()); e.push_back({a, 0});
        return (int)e.size() - 2;
    }
    bool bfs(int s, int t) {
        fill(lvl.begin(), lvl.end(), -1); lvl[s] = 0;
        queue<int> q; q.push(s);
        while (!q.empty()) { int v = q.front(); q.pop();
            for (int id : g[v]) if (e[id].cap > 0 && lvl[e[id].to] < 0) { lvl[e[id].to] = lvl[v] + 1; q.push(e[id].to); } }
        return lvl[t] >= 0;
    }
    ll dfs(int v, int t, ll f) {
        if (v == t) return f;
        for (int &i = it[v]; i < (int)g[v].size(); i++) {
            int id = g[v][i], u = e[id].to;
            if (e[id].cap > 0 && lvl[u] == lvl[v] + 1) {
                ll d = dfs(u, t, min(f, e[id].cap));
                if (d > 0) { e[id].cap -= d; e[id ^ 1].cap += d; return d; }
            }
        }
        return 0;
    }
    ll flow(int s, int t) {
        ll total = 0;
        while (bfs(s, t)) { fill(it.begin(), it.end(), 0); while (ll f = dfs(s, t, INF)) total += f; }
        return total;
    }
    vector<bool> cutSide(int s) {             // after flow(): true = on s's side of the min cut
        vector<bool> seen(g.size()); seen[s] = true; vector<int> st = {s};
        while (!st.empty()) { int v = st.back(); st.pop_back();
            for (int id : g[v]) if (e[id].cap > 0 && !seen[e[id].to]) { seen[e[id].to] = true; st.push_back(e[id].to); } }
        return seen;
    }
};

// ---------------- 14f. more graphs ---------------------------------
// Same conventions as 14b: nodes 1..n, g has n + 1 lists (index 0 unused).
// Everything here uses explicit stacks, so a path of 2e5 nodes will not overflow the stack.

// SCC (strongly connected components), Tarjan, O(n + m). Directed graph g.
// comp[v] = 0..k-1, returns k. The ids come out in REVERSE topological order of the condensation:
// every edge u -> v between different components has comp[u] > comp[v]. (Sinks get the smallest ids.)
// USE WHEN: directed graph: groups where everyone reaches everyone; squash cycles to get a DAG
int scc(const vector<vector<int>>& g, vector<int>& comp) {
    int n = g.size() - 1, timer = 0, k = 0;
    vector<int> tin(n + 1, 0), low(n + 1, 0), it(n + 1, 0), st; vector<bool> on(n + 1, false);
    comp.assign(n + 1, -1);
    for (int s = 1; s <= n; s++) if (!tin[s]) {
        vector<int> cs = {s}; tin[s] = low[s] = ++timer; st.push_back(s); on[s] = true;
        while (!cs.empty()) {
            int u = cs.back();
            if (it[u] < (int)g[u].size()) {
                int v = g[u][it[u]++];
                if (!tin[v]) { tin[v] = low[v] = ++timer; st.push_back(v); on[v] = true; cs.push_back(v); }
                else if (on[v]) low[u] = min(low[u], tin[v]);
            } else {
                if (low[u] == tin[u]) {
                    while (true) { int v = st.back(); st.pop_back(); on[v] = false; comp[v] = k; if (v == u) break; }
                    k++;
                }
                cs.pop_back();
                if (!cs.empty()) low[cs.back()] = min(low[cs.back()], low[u]);
            }
        }
    }
    return k;
}
// condensation: the DAG whose nodes are the components (node = comp id + 1, so nodes 1..k), no duplicate edges.
// Every edge goes from a bigger node id to a smaller one, so a DP over the DAG can just loop ids 1, 2, ..., k.
// USE WHEN: after scc, a dp or reachability count over the resulting DAG
vector<vector<int>> condense(const vector<vector<int>>& g, const vector<int>& comp, int k) {
    vector<vector<int>> h(k + 1);
    for (int u = 1; u < (int)g.size(); u++) for (int v : g[u]) if (comp[u] != comp[v]) h[comp[u] + 1].push_back(comp[v] + 1);
    for (auto& l : h) { sort(all(l)); l.erase(unique(all(l)), l.end()); }
    return h;
}
// Bridges and articulation points (cut vertices) of an UNDIRECTED graph, O(n + m).
// Build the graph with edge ids 0..m-1:  g[u].push_back({v, id}); g[v].push_back({u, id});
// Parallel edges and self-loops are fine (a doubled edge is never a bridge).
// bridge = ids of bridge edges, cut[v] = true if removing v splits its component.
// 2-edge-connected components: delete the bridges, then run components().
// USE WHEN: which single edge or node disconnects the graph when removed
struct Bridges {
    vector<int> bridge; vector<bool> cut;
    Bridges(const vector<vector<pii>>& g) {
        int n = g.size() - 1, timer = 0;
        vector<int> tin(n + 1, 0), low(n + 1, 0), it(n + 1, 0), pe(n + 1, -1);
        cut.assign(n + 1, false);
        for (int s = 1; s <= n; s++) if (!tin[s]) {
            int rootKids = 0; vector<int> st = {s}; tin[s] = low[s] = ++timer;
            while (!st.empty()) {
                int u = st.back();
                if (it[u] < (int)g[u].size()) {
                    auto [v, id] = g[u][it[u]++];
                    if (id == pe[u]) continue;
                    if (tin[v]) low[u] = min(low[u], tin[v]);
                    else { pe[v] = id; tin[v] = low[v] = ++timer; st.push_back(v); }
                } else {
                    st.pop_back();
                    if (st.empty()) break;
                    int p = st.back(); low[p] = min(low[p], low[u]);
                    if (low[u] > tin[p]) bridge.push_back(pe[u]);
                    if (p == s) rootKids++; else if (low[u] >= tin[p]) cut[p] = true;
                }
            }
            if (rootKids >= 2) cut[s] = true;
        }
    }
};
// 2-SAT: n boolean variables 0..n-1; clauses like (x or not y). O(n + clauses) using scc() above.
// either(x, vx, y, vy) adds the clause  (x == vx) OR (y == vy).
//   x -> y        is either(x, false, y, true)        (imply does this for you)
//   "x must be true"  is force(x, true)
//   "not both x and y" is either(x, false, y, false)
// solve(val) returns false if impossible, else fills val[x] with a valid assignment.
// USE WHEN: every item has 2 choices and the rules forbid some pairs of choices
struct TwoSat {
    int n; vector<vector<int>> g;
    TwoSat(int n) : n(n), g(2 * n + 1) {}
    static int lit(int x, bool v) { return 2 * x + (v ? 1 : 2); }     // graph node of the literal "x == v"
    static int neg(int l) { return (l & 1) ? l + 1 : l - 1; }
    void either(int x, bool vx, int y, bool vy) { int a = lit(x, vx), b = lit(y, vy); g[neg(a)].push_back(b); g[neg(b)].push_back(a); }
    void imply(int x, bool vx, int y, bool vy) { either(x, !vx, y, vy); }
    void force(int x, bool v) { either(x, v, x, v); }
    bool solve(vector<bool>& val) {
        vector<int> comp; scc(g, comp); val.assign(n, false);
        for (int x = 0; x < n; x++) {
            int t = comp[lit(x, true)], f = comp[lit(x, false)];
            if (t == f) return false;
            val[x] = t < f;            // Tarjan ids are reverse topological: the later literal in the order is true
        }
        return true;
    }
};
// Kruskal minimum spanning tree with the DSU above. edges are {w, u, v}, nodes 1..n.
// Returns {total weight, whether the graph is connected}. picked (optional) gets the chosen edge indices.
// For the MAXIMUM spanning tree sort descending. O(m log m).
// USE WHEN: cheapest way to connect everything; a path whose largest edge is as small as possible
pair<ll, bool> kruskal(int n, const vector<array<ll, 3>>& e, vector<int>* picked = nullptr) {
    vector<int> idx(e.size()); iota(all(idx), 0);
    sort(all(idx), [&](int a, int b) { return e[a][0] < e[b][0]; });
    DSU d(n); ll total = 0; int used = 0;
    if (picked) picked->clear();
    for (int i : idx) if (d.unite((int)e[i][1], (int)e[i][2])) { total += e[i][0]; used++; if (picked) picked->push_back(i); }
    return {total, used == n - 1 || n <= 1};
}
// Floyd-Warshall all-pairs shortest paths, O(n^3): n up to ~400.
// d[i][j] = edge weight or INF, d[i][i] = 0 (set before calling). Works with negative edges.
// After the call, d[i][i] < 0 for a node means it sits on a negative cycle. d[i][j] = INF means unreachable.
// (With negative cycles other values are meaningless; they are clamped to -INF so nothing overflows.)
// USE WHEN: shortest paths between ALL pairs, n <= 400; 'can i reach j' for all pairs
void floyd(vector<vector<ll>>& d) {
    int n = d.size();
    for (int k = 0; k < n; k++) for (int i = 0; i < n; i++) {
        if (d[i][k] == INF) continue;
        for (int j = 0; j < n; j++) {
            if (d[k][j] == INF) continue;
            d[i][j] = min(d[i][j], max(d[i][k] + d[k][j], -INF));
        }
    }
}
// Bellman-Ford: shortest paths from s with NEGATIVE edges allowed, O(n m).
// e = {u, v, w} directed edges; nodes are 0..n-1 (for nodes 1..n pass n + 1). d[v] = INF if unreachable.
// Returns true if a negative cycle is reachable from s (then d is not trustworthy).
// USE WHEN: negative edge costs, or a route with at most k edges
bool bellmanFord(int n, const vector<array<ll, 3>>& e, int s, vector<ll>& d) {
    d.assign(n, INF); d[s] = 0;
    for (int it = 0; it < n; it++) {
        bool changed = false;
        for (auto& [u, v, w] : e) if (d[u] != INF && d[u] + w < d[v]) { d[v] = d[u] + w; changed = true; }
        if (!changed) return false;
    }
    return true;
}
// find ANY negative cycle in the whole graph (not just from one source): returns its nodes in edge order
// (cycle[i] -> cycle[i+1], and the last -> the first), or an empty vector if there is none. O(n m).
// USE WHEN: can you loop forever and keep gaining (currency exchange)
vector<int> negativeCycle(int n, const vector<array<ll, 3>>& e) {
    vector<ll> d(n, 0); vector<int> p(n, -1); int x = -1;
    for (int it = 0; it < n; it++) {
        x = -1;
        for (auto& [u, v, w] : e) if (d[u] + w < d[v]) { d[v] = max(d[u] + w, -INF); p[v] = u; x = v; }
        if (x < 0) return {};
    }
    for (int i = 0; i < n; i++) x = p[x];          // walk back n steps: now certainly inside the cycle
    vector<int> cyc;
    for (int v = x; ; v = p[v]) { cyc.push_back(v); if (v == x && cyc.size() > 1) break; }
    cyc.pop_back(); reverse(all(cyc)); return cyc;
}
// Euler path / circuit (Hierholzer): walk that uses EVERY edge exactly once. O(n + m).
// Returns the nodes of the walk (m + 1 of them; a circuit starts and ends at the same node),
// or an empty vector if there is none. With no edges it returns {1}.
// Directed: needs out - in = 0 everywhere, or +1 at one start node and -1 at one end node, and all edges connected.
// USE WHEN: a walk that uses every EDGE exactly once (word chains, dominoes)
vector<int> eulerDirected(const vector<vector<int>>& g) {
    int n = g.size() - 1, m = 0, start = -1, first = -1, plus = 0, minus = 0; vector<int> indeg(n + 1, 0);
    for (int u = 1; u <= n; u++) for (int v : g[u]) { indeg[v]++; m++; }
    if (m == 0) return {1};
    for (int u = 1; u <= n; u++) {
        int d = (int)g[u].size() - indeg[u];
        if (d == 1) { plus++; start = u; } else if (d == -1) minus++; else if (d != 0) return {};
        if (first < 0 && !g[u].empty()) first = u;
    }
    if (plus > 1 || minus > 1 || plus != minus) return {};
    if (start < 0) start = first;
    vector<int> ptr(n + 1, 0), st = {start}, path;
    while (!st.empty()) {
        int u = st.back();
        if (ptr[u] < (int)g[u].size()) st.push_back(g[u][ptr[u]++]);
        else { path.push_back(u); st.pop_back(); }
    }
    if ((int)path.size() != m + 1) return {};          // some edges were not reachable: not connected
    reverse(all(path)); return path;
}
// Undirected: build with ids 0..m-1: g[u].push_back({v, id}); g[v].push_back({u, id}); (self-loop: both go to g[u]).
// Needs 0 or 2 nodes of odd degree (start at an odd one), and all edges connected.
vector<int> eulerUndirected(const vector<vector<pii>>& g, int m) {
    int n = g.size() - 1, odd = 0, oddStart = -1, anyStart = -1;
    if (m == 0) return {1};
    for (int u = 1; u <= n; u++) {
        if (g[u].size() & 1) { odd++; if (oddStart < 0) oddStart = u; }
        if (anyStart < 0 && !g[u].empty()) anyStart = u;
    }
    if (odd != 0 && odd != 2) return {};
    int start = odd ? oddStart : anyStart;
    vector<bool> used(m, false); vector<int> ptr(n + 1, 0), st = {start}, path;
    while (!st.empty()) {
        int u = st.back();
        while (ptr[u] < (int)g[u].size() && used[g[u][ptr[u]].second]) ptr[u]++;
        if (ptr[u] == (int)g[u].size()) { path.push_back(u); st.pop_back(); }
        else { auto [v, id] = g[u][ptr[u]++]; used[id] = true; st.push_back(v); }
    }
    if ((int)path.size() != m + 1) return {};
    reverse(all(path)); return path;
}
// ---------------- 14g. more trees ----------------------------------
// Trees: nodes 1..n, g[u] = neighbours, like 14c.

// Euler tour: tin[v] = position of v in a DFS order 0..n-1, tout[v] = last position inside v's subtree.
// The subtree of v is the CONTIGUOUS range tin[v]..tout[v], so "sum over a subtree" is a Fenwick range query
// and "add to a subtree" is a range update. isAnc(a, b) = a is an ancestor of b (or a == b). O(n).
// USE WHEN: subtree questions or updates: a subtree becomes one range of an array
struct EulerTour {
    vector<int> tin, tout, node;                // node[t] = the vertex at position t
    EulerTour(const vector<vector<int>>& g, int r) : tin(g.size(), -1), tout(g.size(), -1) {
        vector<int> st = {r}, it(g.size(), 0), par(g.size(), 0);
        tin[r] = 0; node.push_back(r);
        while (!st.empty()) {
            int u = st.back();
            if (it[u] < (int)g[u].size()) {
                int v = g[u][it[u]++]; if (v == par[u]) continue;
                par[v] = u; tin[v] = node.size(); node.push_back(v); st.push_back(v);
            } else { tout[u] = (int)node.size() - 1; st.pop_back(); }
        }
    }
    bool isAnc(int a, int b) const { return tin[a] <= tin[b] && tin[b] <= tout[a]; }
};
// Small-to-large merging (a.k.a. DSU on tree): to combine child containers into the parent, always pour
// the SMALLER one into the BIGGER one (swap is O(1) for std::set / map / vector). Every element moves
// O(log n) times, so the whole tree costs O(n log^2 n) with a set.
// Example: number of distinct colours inside every subtree. Children come after parents in Rooted::order,
// so looping it backwards means all children are already merged into v when we reach v.
// USE WHEN: every subtree needs the SET of its values (distinct colours in each subtree)
vector<int> distinctColours(const vector<vector<int>>& g, const vector<int>& col, int r) {
    int n = g.size() - 1; Rooted T(g, r); vector<set<int>> s(n + 1); vector<int> ans(n + 1, 0);
    for (int i = (int)T.order.size() - 1; i >= 0; i--) {
        int v = T.order[i], p = T.par[v];
        s[v].insert(col[v]); ans[v] = s[v].size();
        if (p) {
            if (s[p].size() < s[v].size()) swap(s[p], s[v]);
            for (int x : s[v]) s[p].insert(x);
            s[v].clear();
        }
    }
    return ans;
}
// Centroid decomposition: repeatedly cut the tree at its centroid (the node whose removal leaves pieces of
// size <= half). The centroid tree has depth <= log2(n) + 1, and any path a-b passes through the centroid
// that is the lowest common ancestor of a and b in the centroid tree. O(n log n) to build.
// cpar[v] = parent in the centroid tree (0 for the top), cdep[v] = its depth (top = 0),
// dist[v][L] = real distance from v to its centroid ancestor at depth L (v itself is at depth cdep[v]).
// USE WHEN: count or find paths with a property over the whole tree
struct Centroid {
    vector<int> cpar, cdep; vector<vector<int>> dist;
    Centroid(const vector<vector<int>>& g) {
        int n = g.size() - 1; cpar.assign(n + 1, 0); cdep.assign(n + 1, 0); dist.assign(n + 1, {});
        vector<bool> dead(n + 1, false); vector<int> sz(n + 1, 0), par(n + 1, 0), dd(n + 1, 0);
        vector<pii> work = {{1, 0}};                         // {a node of a piece, centroid parent of the piece}
        while (!work.empty()) {
            auto [s, cp] = work.back(); work.pop_back();
            vector<int> ord = {s}; par[s] = 0;               // collect the piece
            for (size_t i = 0; i < ord.size(); i++) { int u = ord[i]; for (int v : g[u]) if (v != par[u] && !dead[v]) { par[v] = u; ord.push_back(v); } }
            for (int u : ord) sz[u] = 1;
            for (int i = (int)ord.size() - 1; i > 0; i--) sz[par[ord[i]]] += sz[ord[i]];
            int tot = ord.size(), c = s;                     // walk down toward the heavy child until balanced
            for (bool moved = true; moved; ) {
                moved = false;
                for (int v : g[c]) if (!dead[v] && v != par[c] && sz[v] * 2 > tot) { c = v; moved = true; break; }
            }
            cpar[c] = cp; cdep[c] = cp ? cdep[cp] + 1 : 0;
            vector<int> q = {c}; par[c] = 0; dd[c] = 0;      // distances from c inside the piece
            for (size_t i = 0; i < q.size(); i++) {
                int u = q[i]; dist[u].push_back(dd[u]);
                for (int v : g[u]) if (v != par[u] && !dead[v]) { par[v] = u; dd[v] = dd[u] + 1; q.push_back(v); }
            }
            dead[c] = true;
            for (int v : g[c]) if (!dead[v]) work.push_back({v, c});
        }
    }
};
// Example use: closest marked node. mark(v) and nearest(v) are O(log n); nearest = 1e9 if nothing is marked.
struct NearestMarked {
    const Centroid& ct; vector<int> best;
    NearestMarked(const Centroid& ct) : ct(ct), best(ct.cpar.size(), (int)1e9) {}
    void mark(int v) { int L = ct.cdep[v]; for (int a = v; a; a = ct.cpar[a], L--) best[a] = min(best[a], ct.dist[v][L]); }
    int nearest(int v) { int r = (int)1e9, L = ct.cdep[v]; for (int a = v; a; a = ct.cpar[a], L--) r = min(r, best[a] + ct.dist[v][L]); return r; }
};
// Heavy-light decomposition: any tree path splits into O(log n) pieces, each a contiguous range of pos[],
// so path queries become O(log^2 n) with the Seg from 14d. Seg's op must be commutative (sum, min, max, gcd, xor).
// path(a, b)            = op over the values of all nodes on the path a..b
// path(a, b, true)      = values stored on EDGES: put the value of edge (parent, v) at node v (the lower end);
//                         the LCA's own value is skipped
// subtree(v)            = op over v's whole subtree (pos is a real DFS order with the heavy child first)
// setVal(v, x) changes one node's value. val is indexed by node (size n + 1).
// USE WHEN: questions on tree paths while values change
struct HLD {
    vector<int> par, dep, sz, heavy, head, pos; Seg seg;
    HLD(const vector<vector<int>>& g, int r, const vector<ll>& val)
        : par(g.size(), 0), dep(g.size(), 0), sz(g.size(), 1), heavy(g.size(), 0), head(g.size(), 0), pos(g.size(), 0), seg(max<int>(1, (int)g.size() - 1)) {
        Rooted T(g, r); par = T.par; dep = T.dep;
        for (int i = (int)T.order.size() - 1; i > 0; i--) { int v = T.order[i]; sz[par[v]] += sz[v]; }
        for (int v : T.order) { int best = 0; for (int c : g[v]) if (c != par[v] && (!best || sz[c] > sz[best])) best = c; heavy[v] = best; }
        int cur = 0; vector<int> st = {r}; head[r] = r;
        while (!st.empty()) {
            int u = st.back(); st.pop_back(); pos[u] = cur++; seg.set(pos[u], val[u]);
            for (int c : g[u]) if (c != par[u] && c != heavy[u]) { head[c] = c; st.push_back(c); }
            if (heavy[u]) { head[heavy[u]] = head[u]; st.push_back(heavy[u]); }   // pushed last = visited next
        }
    }
    void setVal(int v, ll x) { seg.set(pos[v], x); }
    ll path(int a, int b, bool edges = false) {
        ll r = Seg::ID;
        while (head[a] != head[b]) {
            if (dep[head[a]] < dep[head[b]]) swap(a, b);
            r = Seg::op(r, seg.query(pos[head[a]], pos[a] + 1)); a = par[head[a]];
        }
        if (dep[a] > dep[b]) swap(a, b);
        return Seg::op(r, seg.query(pos[a] + (edges ? 1 : 0), pos[b] + 1));
    }
    ll subtree(int v) { return seg.query(pos[v], pos[v] + sz[v]); }
    int lca(int a, int b) {
        while (head[a] != head[b]) { if (dep[head[a]] < dep[head[b]]) swap(a, b); a = par[head[a]]; }
        return dep[a] < dep[b] ? a : b;
    }
};
// ---------------- 14h. min cost max flow ---------------------------
// Send as much flow as possible from s to t, as cheaply as possible (each edge has a capacity and a cost per unit).
// Nodes 0..n-1 like Flow. Uses SPFA (queue Bellman-Ford) each round, so NEGATIVE costs are fine as long as
// there is no negative cycle. Typical: assignment problems (workers -> jobs with costs, cap 1), transport.
// run(s, t) returns {flow, cost}; run(s, t, k) stops after k units (cheapest k units). About O(flow * V * E) worst case,
// fast in practice. add() returns the edge id; e[id].cap is what is left, so flow on the edge = e[id ^ 1].cap.
// USE WHEN: matching or assignment where each pairing has a cost
struct MCMF {
    struct E { int to; ll cap, cost; };
    vector<E> e; vector<vector<int>> g;
    MCMF(int n) : g(n) {}
    int add(int a, int b, ll cap, ll cost) {
        g[a].push_back(e.size()); e.push_back({b, cap, cost});
        g[b].push_back(e.size()); e.push_back({a, 0, -cost});
        return (int)e.size() - 2;
    }
    pair<ll, ll> run(int s, int t, ll limit = INF) {
        int n = g.size(); ll flow = 0, cost = 0;
        while (flow < limit) {
            vector<ll> d(n, INF); vector<int> pe(n, -1); vector<bool> inq(n, false); deque<int> q;
            d[s] = 0; q.push_back(s);
            while (!q.empty()) {
                int u = q.front(); q.pop_front(); inq[u] = false;
                for (int id : g[u]) if (e[id].cap > 0 && d[u] + e[id].cost < d[e[id].to]) {
                    int v = e[id].to; d[v] = d[u] + e[id].cost; pe[v] = id;
                    if (!inq[v]) { inq[v] = true; q.push_back(v); }
                }
            }
            if (d[t] == INF) break;
            ll f = limit - flow;
            for (int v = t; v != s; v = e[pe[v] ^ 1].to) f = min(f, e[pe[v]].cap);
            for (int v = t; v != s; v = e[pe[v] ^ 1].to) { e[pe[v]].cap -= f; e[pe[v] ^ 1].cap += f; }
            flow += f; cost += f * d[t];
        }
        return {flow, cost};
    }
};
// ---------------- 16. geometry (integer points) ---------------------
// All exact in long long. Cross products reach about 8 * (max coordinate)^2, so keep |coordinates| <= 1e9.
struct Pt {
    ll x, y;
    Pt operator+(const Pt& o) const { return {x + o.x, y + o.y}; }
    Pt operator-(const Pt& o) const { return {x - o.x, y - o.y}; }
    Pt operator*(ll k) const { return {x * k, y * k}; }
    bool operator==(const Pt& o) const { return x == o.x && y == o.y; }
    bool operator<(const Pt& o) const { return x != o.x ? x < o.x : y < o.y; }
};
ll cross(Pt a, Pt b) { return a.x * b.y - a.y * b.x; }     // > 0 if b is counter-clockwise from a
ll dot(Pt a, Pt b) { return a.x * b.x + a.y * b.y; }
ll dist2(Pt a, Pt b) { return dot(a - b, a - b); }          // squared distance (no sqrt, stays exact)
// orientation of a -> b -> c: +1 left turn (counter-clockwise), -1 right turn, 0 on one line
// USE WHEN: is c left or right of the line a-b; are three points on one line
int orient(Pt a, Pt b, Pt c) { ll v = cross(b - a, c - a); return (v > 0) - (v < 0); }
// is p on the closed segment a-b
bool onSeg(Pt a, Pt b, Pt p) {
    return cross(b - a, p - a) == 0 && min(a.x, b.x) <= p.x && p.x <= max(a.x, b.x) && min(a.y, b.y) <= p.y && p.y <= max(a.y, b.y);
}
// do the closed segments a-b and c-d share at least one point (touching ends and overlaps count)
// USE WHEN: do two segments touch or cross
bool segInter(Pt a, Pt b, Pt c, Pt d) {
    int o1 = orient(a, b, c), o2 = orient(a, b, d), o3 = orient(c, d, a), o4 = orient(c, d, b);
    if (o1 != o2 && o3 != o4) return true;
    return onSeg(a, b, c) || onSeg(a, b, d) || onSeg(c, d, a) || onSeg(c, d, b);
}
// convex hull, Andrew's monotone chain, O(n log n). Counter-clockwise, NO collinear points on the edges,
// no repeated first point. Fewer than 3 distinct points (or all on a line) gives the 1 or 2 end points.
// USE WHEN: the outer boundary of points; the farthest pair lies on it
vector<Pt> convexHull(vector<Pt> p) {
    sort(all(p)); p.erase(unique(all(p)), p.end());
    int n = p.size(); if (n < 3) return p;
    vector<Pt> h(2 * n); int k = 0;
    for (int i = 0; i < n; i++) { while (k >= 2 && orient(h[k - 2], h[k - 1], p[i]) <= 0) k--; h[k++] = p[i]; }
    for (int i = n - 2, t = k + 1; i >= 0; i--) { while (k >= t && orient(h[k - 2], h[k - 1], p[i]) <= 0) k--; h[k++] = p[i]; }
    h.resize(k - 1); return h;
}
// TWICE the signed area of a polygon given in order: positive if counter-clockwise (an integer, so exact).
// Area = that / 2. For a lattice polygon: boundary points b, inside points i: area = i + b/2 - 1 (Pick).
// USE WHEN: area of a polygon; lattice points inside (Pick)
ll area2(const vector<Pt>& p) { ll s = 0; for (size_t i = 0; i < p.size(); i++) s += cross(p[i], p[(i + 1) % p.size()]); return s; }
// point in a polygon (any simple polygon, either direction): 0 outside, 1 on the boundary, 2 strictly inside. O(n).
// USE WHEN: is a point inside a polygon
int inPolygon(const vector<Pt>& poly, Pt p) {
    bool in = false; int n = poly.size();
    for (int i = 0; i < n; i++) {
        Pt a = poly[i], b = poly[(i + 1) % n];
        if (onSeg(a, b, p)) return 1;
        if ((a.y > p.y) != (b.y > p.y)) {                  // the edge crosses the horizontal line through p
            ll c = cross(b - a, p - a);                    // p is left of a->b exactly when the crossing is to p's right
            if ((b.y > a.y) ? c > 0 : c < 0) in = !in;
        }
    }
    return in ? 2 : 0;
}
// closest pair of points: smallest SQUARED distance, O(n log n) sweep line. Needs n >= 2.
// (For farthest pair: take the convex hull, then the answer is between two hull points; for n small just try all.)
// USE WHEN: the two nearest points among up to 1e5-1e6 points
ll closestPair(vector<Pt> p) {
    sort(all(p)); set<pll> s; ll best = INF; int j = 0;     // s holds {y, x} of the points still within reach
    for (int i = 0; i < (int)p.size(); i++) {
        while (j < i && (p[i].x - p[j].x) * (p[i].x - p[j].x) >= best) { s.erase({p[j].y, p[j].x}); j++; }
        ll d = (ll)sqrtl(best) + 1;
        for (auto it = s.lower_bound({p[i].y - d, LLONG_MIN}); it != s.end() && it->first <= p[i].y + d; ++it) {
            ll dx = it->second - p[i].x, dy = it->first - p[i].y; best = min(best, dx * dx + dy * dy);
        }
        s.insert({p[i].y, p[i].x});
    }
    return best;
}
// ---------------- 17. dp helpers ------------------------------------
// Sliding window best value: res[i] = best of a[i..i+k-1] for every window, O(n) with a monotonic deque.
// The deque keeps indices whose values are "better" going forward, so the front is always the answer.
// USE WHEN: max or min of every window of length k
template <class Better> vector<ll> slidingWindow(const vector<ll>& a, int k, Better better) {
    deque<int> q; vector<ll> res;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!q.empty() && !better(a[q.back()], a[i])) q.pop_back();
        q.push_back(i);
        if (q.front() <= i - k) q.pop_front();
        if (i >= k - 1) res.push_back(a[q.front()]);
    }
    return res;
}
vector<ll> slidingMin(const vector<ll>& a, int k) { return slidingWindow(a, k, less<ll>()); }
vector<ll> slidingMax(const vector<ll>& a, int k) { return slidingWindow(a, k, greater<ll>()); }
// Longest increasing subsequence, O(n log n): returns the INDICES of one longest one (its length = size).
// strict = true: a[i1] < a[i2] < ...; strict = false: non-decreasing (a[i1] <= a[i2] <= ...).
// Longest decreasing: run it on the negated array.
// USE WHEN: longest increasing subsequence; after sorting by one coordinate, the longest chain of nested or compatible things
vector<int> lis(const vector<ll>& a, bool strict = true) {
    vector<ll> tail; vector<int> tailIdx, prv(a.size(), -1);
    for (int i = 0; i < (int)a.size(); i++) {
        auto it = strict ? lower_bound(all(tail), a[i]) : upper_bound(all(tail), a[i]);
        int k = it - tail.begin();
        if (it == tail.end()) { tail.push_back(a[i]); tailIdx.push_back(i); } else { *it = a[i]; tailIdx[k] = i; }
        prv[i] = k ? tailIdx[k - 1] : -1;
    }
    vector<int> res;
    if (!tail.empty()) for (int i = tailIdx.back(); i >= 0; i = prv[i]) res.push_back(i);
    reverse(all(res)); return res;
}
// Li Chao tree: keep a set of lines y = m*x + b, ask for the MINIMUM at an integer x in [lo, hi].
// add and query are O(log(hi - lo)); lines may arrive in any order (the convex hull trick without the
// sorted-slopes condition). Maximum: add(-m, -b) and negate the answer. Keep |m * x| + |b| below 4e18.
// Typical dp: dp[i] = min over j of (dp[j] + cost with a product i * something_j).
// (If slopes arrive sorted and queries too, a plain deque "monotone convex hull trick" is O(n) but Li Chao is safer.)
// USE WHEN: dp[i] = min over j of (m[j] * x[i] + b[j])
struct LiChao {
    struct Ln { ll m, b; ll at(ll x) const { return m * x + b; } };
    struct Node { Ln ln; int l = -1, r = -1; };
    ll lo, hi; vector<Node> t;
    LiChao(ll lo, ll hi) : lo(lo), hi(hi) { t.push_back({{0, INF}}); }     // the empty line is the constant INF
    void add(ll m, ll b) {
        int x = 0; ll l = lo, r = hi; Ln nw{m, b};
        while (true) {
            ll mid = l + (r - l) / 2;
            if (nw.at(mid) < t[x].ln.at(mid)) swap(nw, t[x].ln);
            if (l == r) return;
            int go;
            if (nw.at(l) < t[x].ln.at(l)) go = 0; else if (nw.at(r) < t[x].ln.at(r)) go = 1; else return;
            int& ch = go ? t[x].r : t[x].l;
            if (ch < 0) { int id = t.size(); ch = id; t.push_back({nw}); return; }   // (ch is set before the push_back, so it is never used dangling)
            x = ch; if (go) l = mid + 1; else r = mid;
        }
    }
    ll query(ll x) const {
        int u = 0; ll l = lo, r = hi, res = INF;
        while (u >= 0) {
            res = min(res, t[u].ln.at(x));
            if (l == r) break;
            ll mid = l + (r - l) / 2;
            if (x <= mid) { u = t[u].l; r = mid; } else { u = t[u].r; l = mid + 1; }
        }
        return res;
    }
};
// Digit DP skeleton: count x in [1, N] that satisfy a property of its decimal digits.
// State = (position, last digit placed (10 = only leading zeros so far), tight). "tight" means every digit so far
// equals N's digit, so the next digit is capped by N's digit. Memoise on everything except tight=true's single path.
// Example property here: no two equal neighbouring digits. To change it: change what `last` remembers
// (digit sum so far, count of some digit, remainder mod k, ...) and the check inside the loop.
// For a range [L, R]:  digitDP(R) - digitDP(L - 1).  digitDP(0) = 0.
// USE WHEN: count numbers in [L, R] by a property of their digits, R up to 1e18
ll digitDP(ll N) {
    string s = to_string(N); int n = s.size();
    vector<array<array<ll, 2>, 11>> memo(n);
    for (auto& a : memo) for (auto& b : a) b.fill(-1);
    auto go = [&](auto&& self, int pos, int last, bool tight) -> ll {
        if (pos == n) return last != 10 ? 1 : 0;           // count only numbers that actually started (>= 1)
        ll& r = memo[pos][last][tight];
        if (r >= 0) return r;
        r = 0; int hi = tight ? s[pos] - '0' : 9;
        for (int d = 0; d <= hi; d++) {
            if (last != 10 && d == last) continue;          // the property
            int nl = (last == 10 && d == 0) ? 10 : d;       // leading zeros do not count as digits
            r += self(self, pos + 1, nl, tight && d == hi);
        }
        return r;
    };
    return go(go, 0, 10, true);
}
// 0/1 knapsack: best total value with total weight <= W, each item once, O(n W). (Loop c DOWNWARDS so an item is used once;
// loop upwards instead for the unbounded version where items repeat.)
// USE WHEN: pick items under a weight limit, n * W <= about 1e8
ll knapsack01(const vector<int>& w, const vector<ll>& v, int W) {
    vector<ll> dp(W + 1, 0);
    for (size_t i = 0; i < w.size(); i++) for (int c = W; c >= w[i]; c--) dp[c] = max(dp[c], dp[c - w[i]] + v[i]);
    return dp[W];
}
// bitset subset sum: bit s of the result is set if some subset of a sums to s (s < N). O(n * N / 64).
// Example: subsetSums<100001>(a)[s]. N is a compile-time constant, so pick it a little above the largest sum you need.
// USE WHEN: which totals can be made, total sum up to about 1e6
template <int N> bitset<N> subsetSums(const vector<int>& a) {
    bitset<N> b; b[0] = 1;
    for (int x : a) b |= b << x;
    return b;
}
// ---------------- 18. misc ------------------------------------------
// Ternary search on integers for the minimum of a CONVEX function (or any function that strictly falls then
// strictly rises). Compares f(m) with f(m + 1), so it is just a binary search on the slope. O(log(hi - lo)) calls.
// Returns an argmin in [lo, hi]. Maximum: pass -f. (Plateaus away from the minimum break it.)
// USE WHEN: a cost that falls and then rises (one valley), whole-number answer
template <class F> ll ternaryMinInt(ll lo, ll hi, F f) {
    while (lo < hi) { ll m = lo + (hi - lo) / 2; if (f(m) <= f(m + 1)) hi = m; else lo = m + 1; }
    return lo;
}
// Ternary search on doubles for the minimum of a unimodal function on [lo, hi]. 100 rounds is plenty.
// USE WHEN: a cost with one valley over real numbers (best point, best time, best angle)
template <class F> double ternaryMinDouble(double lo, double hi, F f) {
    for (int i = 0; i < 100; i++) {
        double a = lo + (hi - lo) / 3, b = hi - (hi - lo) / 3;
        if (f(a) < f(b)) hi = b; else lo = a;
    }
    return (lo + hi) / 2;
}
// Sprague-Grundy: a game position is a loss for the player to move iff its Grundy value is 0.
// grundy(state) = mex (smallest non-negative number NOT present) of the Grundy values of the states you can move to.
// Several independent games played together: xor their Grundy values; non-zero = first player wins.
// USE WHEN: a game that is a sum of independent piles or parts: xor their Grundy values
int mexOf(vector<int> v) {
    sort(all(v)); int m = 0;
    for (int x : v) { if (x == m) m++; else if (x > m) break; }
    return m;
}
// example: one pile, a move removes any amount from `moves`; returns the Grundy value of piles 0..n
vector<int> grundySubtraction(int n, const vector<int>& moves) {
    vector<int> gr(n + 1, 0);
    for (int i = 1; i <= n; i++) { vector<int> nxt; for (int m : moves) if (m <= i) nxt.push_back(gr[i - m]); gr[i] = mexOf(nxt); }
    return gr;
}
// random numbers: rnd(lo, hi) in section 19c; shuffle a vector with shuffle(all(a), rng). Never rand(): weak, and hack tests predict it.
// Ordered set with order statistics (find_by_order(k) = k-th smallest, order_of_key(x) = how many are < x).
// Needs GCC's policy-based data structures, so it is wrapped in a guard: it is skipped on Apple clang (so the file
// still compiles on a Mac) and active on the judge's GCC. Use pair<x, id> as the key for a multiset.
//   OrderedSet<int> s; s.insert(5); s.find_by_order(0); s.order_of_key(7); s.erase(5);
#ifdef __GNUC__
#ifndef __clang__
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
template <class T> using OrderedSet = __gnu_pbds::tree<T, __gnu_pbds::null_type, less<T>, __gnu_pbds::rb_tree_tag, __gnu_pbds::tree_order_statistics_node_update>;
#endif
#endif
// Interactive problems: print the query, then FLUSH, then read the reply. Use  cout << q << endl;  (endl flushes)
// or  cout << q << "\n"; cout.flush();  Without the flush the judge never sees it and you get "idle limit exceeded".
// Keep ios::sync_with_stdio(false) as usual (flushing still works), never mix scanf/printf with cin/cout,
// and stop at once if the judge answers -1 (wrong query).
// ---------------- 19. debugging and precision -----------------------
// EVERY compile:   g++ -std=c++17 -O2 -Wall -Wextra -Wshadow a.cpp -o a
// When it is wrong (Linux, Mac):   g++ -std=c++17 -g -fsanitize=address,undefined -D_GLIBCXX_DEBUG a.cpp -o a
//   Windows g++ (no sanitizers):   g++ -std=c++17 -g -D_GLIBCXX_DEBUG -Wall -Wextra -Wshadow a.cpp -o a
// Reading a report: first line = the kind (heap-buffer-overflow = outside a vector, heap-use-after-free = a dead
// reference or iterator, stack-overflow = recursion too deep, "runtime error: signed integer overflow" = int * int),
// then the first "#" line that names YOUR file gives the line. Fix the first report, run again.
// Sanitizers are 5x slow: never submit or time with them. They do NOT catch: a variable never set (the warnings
// do), wrong logic, state not cleared between tests. For those: stress test.
//
// Stress test: section 19b.
//
// Stack for deep recursion: Linux  ulimit -s unlimited ;  Windows  g++ ... -Wl,--stack,268435456
// Time the worst test:  time ./a < big.txt   (the -O2 build).
//
// Verdicts. WA: overflow (read every *), n = 1 / all equal / zero / negative, state between tests, < vs <=.
//   RE: index outside, array one too small, division by zero, deep recursion, *end(), comparator with <=.
//   TLE: count operations (1e8 simple per second), endl in a loop, clearing a big array per test.
//
// long double: on x86 g++ it keeps 64 bits (every long long exactly); double keeps 53 (exact only to 9e15).
//   Check the machine: numeric_limits<long double>::digits is 64 (real) or 53 (only a double).
//   Use sqrtl, fabsl, constants like 0.1L, print with cout << fixed << setprecision(10). Never == on floats.
//   Never pow / floor / ceil / log for an exact whole number. ceil(a / b) = (a + b - 1) / b.
//   Compare fractions by cross-multiplying. Exact products above 9e18: (__int128)a * b.

// floor of the square root of x (0 <= x <= about 9e18): float guess, then step to the exact value
// USE WHEN: an exact square root of a number near 1e18
ll isqrt(ll x) {
    ll s = (ll)sqrtl(x);
    while (s * s > x) s--;
    while ((s + 1) * (s + 1) <= x) s++;
    return s;
}
// print a 128-bit number (cout cannot)
void print128(__int128 x) {
    if (x < 0) { cout << '-'; x = -x; }
    string s; do { s += char('0' + (int)(x % 10)); x /= 10; } while (x > 0);
    reverse(all(s)); cout << s;
}
// would a * b go over lim? (a, b, lim >= 0; no overflow inside the test)
// USE WHEN: a product inside a comparison may pass 9e18 (binary search checks)
bool mulOver(ll a, ll b, ll lim) { return a != 0 && b > lim / a; }
// dbg(x, y): prints "line 12: x, y = 3 | [1 2 ]" to cerr, only when compiled with -DLOCAL (nothing on the judge)
#ifdef LOCAL
template <class T> void dbgOne(const T &x) { cerr << x; }
template <class T> void dbgOne(const vector<T> &v) { cerr << "["; for (auto &x : v) { dbgOne(x); cerr << " "; } cerr << "]"; }
template <class A, class B> void dbgOne(const pair<A, B> &p) { cerr << "("; dbgOne(p.first); cerr << ", "; dbgOne(p.second); cerr << ")"; }
void dbgAll() { cerr << "\n"; }
template <class T, class... R> void dbgAll(const T &x, const R &...r) { dbgOne(x); if (sizeof...(r)) cerr << " | "; dbgAll(r...); }
#define dbg(...) (cerr << "line " << __LINE__ << ": " << #__VA_ARGS__ << " = ", dbgAll(__VA_ARGS__))
#else
#define dbg(...) void(0)
#endif

// ---------------- 19b. stress testing -------------------------------
// WHEN: wrong answer and 10 minutes of reading found nothing; or before sending a greedy / a formula you did not prove.
// THREE FILES. sol.cpp = the real solution. brute.cpp = slow and obviously right, written from the STATEMENT, not from sol
//   (best: another teammate writes it). gen.cpp = prints ONE tiny random test, seed = first argument (code in 19c).
// RUN (bash, Linux and Mac). Save as s.sh, run: bash s.sh
//$ g++ -O2 -std=c++17 sol.cpp -o sol && g++ -O2 -std=c++17 brute.cpp -o brute && g++ -O2 -std=c++17 gen.cpp -o gen || exit
//$ for ((i = 1; ; i++)); do ./gen $i > in; ./sol < in > out || { echo "CRASH on test $i"; break; }; ./brute < in > ok;
//$ if ! cmp -s out ok; then echo "WRONG on test $i"; cat in; echo "sol:"; cat out; echo "brute:"; cat ok; break; fi; echo "ok $i"; done
// RUN (Python, any system; works for sol.py too: use ['python3', 'sol.py'] in place of ['./sol']). Save as s.py:
//$ import subprocess as sp
//$ for i in range(1, 10 ** 9):
//$     t = sp.run(['./gen', str(i)], capture_output=True, text=True).stdout
//$     a = sp.run(['./sol'], input=t, capture_output=True, text=True); b = sp.run(['./brute'], input=t, capture_output=True, text=True)
//$     if a.returncode != 0 or a.stdout.split() != b.stdout.split(): print('test', i); print(t); print('sol:', a.stdout); print('brute:', b.stdout); break
// GENERATOR IN PYTHON (fastest to type; works whatever language sol and brute are in). Save as gen.py:
//$ import sys, random
//$ random.seed(int(sys.argv[1]))
//$ from random import randint as R
//$ n = R(1, 6)
// then add ONE block below. Each prints a whole test. If the input starts with the number of tests, put print(1) first.
// ARRAY:
//$ print(n); print(*[R(-3, 3) for _ in range(n)])
// PERMUTATION of 1..n:
//$ p = list(range(1, n + 1)); random.shuffle(p); print(n); print(*p)
// DISTINCT VALUES: (wrap in sorted(...) for an increasing array)
//$ print(n); print(*random.sample(range(1, 20), n))
// STRING: ('01' for a binary string)
//$ print(n); print(''.join(random.choice('abc') for _ in range(n)))
// ARRAY AND k:
//$ print(n, R(1, n)); print(*[R(1, 4) for _ in range(n)])
// TREE (labels shuffled):
//$ p = list(range(1, n + 1)); random.shuffle(p); print(n)
//$ for i in range(1, n): print(p[R(0, i - 1)], p[i])
// CONNECTED GRAPH (m edges, no loops, no repeated edges; for weights print(u, v, R(1, 5))):
//$ es = {(R(1, v - 1), v) for v in range(2, n + 1)}; m = R(n - 1, n * (n - 1) // 2)
//$ while len(es) < m:
//$     u, v = sorted(random.sample(range(1, n + 1), 2)); es.add((u, v))
//$ print(n, m)
//$ for u, v in es: print(u, v)
// ANY GRAPH (may be disconnected): the same with  es = set(); m = R(0, n * (n - 1) // 2)
// QUERIES l r after the array:
//$ q = R(1, 5); print(q)
//$ for _ in range(q): l = R(1, n); print(l, R(l, n))
// GRID:
//$ m = R(1, 4); print(n, m)
//$ for _ in range(n): print(''.join(random.choice('.#') for _ in range(m)))
// SEGMENTS l r:
//$ print(n)
//$ for _ in range(n): l = R(1, 8); print(l, R(l, 8))
// SEVERAL TESTS IN ONE FILE: put the block in  def one():  with  n = R(1, 6)  inside, then
//$ t = R(1, 3); print(t)
//$ for _ in range(t): one()
//   then use  python3 gen.py $i > in  in the bash loop, or ['python3', 'gen.py', str(i)] in s.py. A C++ generator is in 19c.
//   A Python solution or brute: python3 sol.py < in > out  (bash), ['python3', 'sol.py'] (s.py). Nothing else changes.
// Windows cmd:
//$ for /l %i in (1,1,100000) do (gen %i > in & sol < in > out & brute < in > ok & fc out ok > nul || pause)
// MAKE THE TESTS BITE. n <= 6 and values in -3..3 or 1..4: small numbers give equal values, zeros and ties, which is where bugs live.
//   The input has t tests: print t = 1. Print the failing test and fix THAT one by hand: it is tiny.
//   Nothing fails after 2000 tests: raise n to 8-10, change the value range, try special shapes (all equal, sorted, a path, a star),
//   then suspect the statement: brute and sol may share the same wrong reading. Read it again, check the samples by hand.
// "PRINT ANY" problems: outputs differ, so do not compare files. Compare only the first number (the best value) with the brute, and
//   write check.cpp that reads in and out and verifies the printed answer is legal (returns 1 if not): add  ./check in out || break
// TOO SLOW or never ends: make gen print the LARGEST test (worst shapes: all equal, sorted, a path, a star) and run  time ./sol < in
// Stack crash on a deep path: run  ulimit -s unlimited  in that terminal first.

// ---------------- 19c. generators for gen.cpp ------------------------
// gen.cpp:  int main(int c, char **v) { rng.seed(atoll(v[1])); int n = rnd(1, 6); cout << 1 << "\n" << n << "\n";
//   for (ll x : genArray(n, -3, 3)) cout << x << " "; cout << "\n"; }     needs rng (section 14) and the functions below.
ll rnd(ll lo, ll hi) { return uniform_int_distribution<ll>(lo, hi)(rng); }      // random number in [lo, hi]; never rand()
vector<ll> genArray(int n, ll lo, ll hi) { vector<ll> a(n); for (ll &x : a) x = rnd(lo, hi); return a; }
vector<int> genPerm(int n) { vector<int> p(n); iota(all(p), 1); shuffle(all(p), rng); return p; }      // a permutation of 1..n
string genString(int n, int letters) { string s(n, 'a'); for (char &ch : s) ch = char('a' + rnd(0, letters - 1)); return s; }
// random tree on 1..n as n - 1 edges. shape 0: random, 1: path, 2: star. Labels are shuffled so node 1 is not special.
vector<pii> genTree(int n, int shape = 0) {
    vector<int> id = genPerm(n); vector<pii> e;
    for (int v = 2; v <= n; v++) { int par = shape == 1 ? v - 1 : shape == 2 ? 1 : rnd(1, v - 1); e.push_back({id[par - 1], id[v - 1]}); }
    shuffle(all(e), rng); return e;
}
// connected simple graph on 1..n with m edges (n - 1 <= m <= n(n-1)/2): a random tree plus random extra edges
vector<pii> genGraph(int n, int m) {
    vector<pii> e = genTree(n); set<pii> used;
    for (auto [a, b] : e) used.insert({min(a, b), max(a, b)});
    while ((int)e.size() < m) { int a = rnd(1, n), b = rnd(1, n); if (a != b && used.insert({min(a, b), max(a, b)}).second) e.push_back({a, b}); }
    return e;
}

// ---------------- 20. time and memory (TLE, MLE) -------------------
// Budget: 1e8 simple steps per second is safe; 1e9 only if the body is one add / compare walking an array in order.
//   Worst case = (sum of n over all tests) x (work per element). Timings here: our laptop, -O2; assume a judge is 2-3x slower.
// n -> slowest thing that passes:  10: n! (10! = 3.6e6, 11! = 4e7, 12! = 4.8e8 NO) | 15: 3^n submasks (3^15 = 1.4e7, 3^18 = 3.9e8 NO) |
//   20: 2^n * n (2e7) | 25: 2^n (3.4e7) | 40: 2^(n/2) meet in the middle | 500: n^3 (1.25e8) | 5000: n^2 (2.5e7) |
//   2e5: n log n, n log^2 n (6.5e7), n sqrt n (9e7) | 1e6: n log n (2e7) | 1e7-1e8: O(n), few arrays | 1e12-1e14: sqrt n | 1e18: log n, O(1).
// O(1), harmless in a loop: v[i], size() of anything (set and map too), push_back, pop_back, back(), s += c, queue / deque push pop,
//   swap(a, b) of two whole containers, unordered_map / unordered_set lookup, __builtin_popcount, min, max, abs.
// O(log n), fine up to ~1e6 calls: set / map insert, erase, find, count, st.lower_bound(x), m[x], priority_queue push / pop,
//   lower_bound on a sorted VECTOR, gcd, modpow, modular inverse.
// O(n), DANGEROUS inside a loop over n: a == b or a < b on vectors / sets / maps / strings; copying one (b = a, pass by value, return by
//   value from a loop); v.erase(v.begin()), v.insert(v.begin(), x); find / count / max_element / accumulate / reverse over all(v);
//   s.substr, s = s + c, s.find(t), strlen(s) in a loop condition; memset / fill / vector<int>(MAXN) of a full-size array.
// Traps: lower_bound(all(st), x) on a SET walks the whole set: 200 calls on 1e6 elements = 16 s, st.lower_bound(x) 1e6 calls = 0.1 s.
//   distance(st.begin(), it) and advance(it, k) on a set are O(n) too: positions in a set need the ordered set (18).
//   m[x] CREATES x when it is missing (the map grows): test with m.count(x) or m.find(x). multiset: count(x) is O(log n + copies),
//   erase(x) removes ALL copies, erase(find(x)) removes one. endl flushes: 2e6 lines = 2.8 s, with '\n' 0.1 s. cin needs the two lines in main.
// Measured, 1e6 elements: sort 0.02 s (1e7: 0.2 s) | set insert 0.2 s, map 0.25 s, unordered_map 0.1 s | priority_queue push + pop 0.05 s |
//   sorted vector + lower_bound instead of a set: about 5x faster | 1e8 times "% m": 0.3 s | 1e8 jumps around a 1e7 array: 0.2 s, in
//   order: ~0 | 1e7 gcd: 0.3 s | v.erase(v.begin()) 1e5 times: 0.3 s | a 1e5 vector passed by value 1e5 times: 0.5 s.
// Many tests (t up to 1e4, sum of n bounded): NEVER clear a full-size array per test (1e4 x 2e5 = 2e9): clear 0..n only, or use
//   vector<int>(n + 1) of this test's size. Sieve, factorials, tables: build ONCE before the loop over tests.
// Memory: int 4 B, ll 8 B, pair<ll,ll> 16 B, bool / char 1 B, bitset 1 bit. 1e6 ints = 4 MB. 256 MB = 6.7e7 ints or 3.3e7 ll.
//   int a[5000][5000] = 95 MB ok; ll a[10000][10000] = 763 MB NO; bitset of 1e8 = 12 MB. set / map: about 50 B per element.
//   Big arrays: global or vector, never local (a local int[3000000] crashed here: RE, not MLE). Recursion: 1e5 deep fine, 1e6 see 19.
// Fixes: const & parameters; map -> array when keys < 1e7, else sort + unique + lower_bound; set -> sorted vector when nothing is
//   inserted later; "% M" after + or - -> if (x >= M) x -= M; inner loop walks memory in order; unordered_map: m.reserve(2 * n).

// ---------------- 21. mex, games, patterns, when stuck ---------------
// MEX (smallest missing value >= 0). mex of n numbers <= n: values above n never matter, so a count array of size n + 1 is enough.
//   mex >= k exactly when 0..k-1 are all there; mex = k also needs k missing. Adding elements never lowers it (prefix mex only rises),
//   removing never raises it. With updates or a sliding window: cnt[] plus a set of the missing values in 0..n; mex = *missing.begin().
//   permutation of 0..n-1: a subarray has mex >= k exactly when it covers the positions of 0..k-1, i.e. [min pos, max pos]: grow that
//   interval as k goes up. Two bags, largest mexA + mexB: (first value with count 0) + (first value with count <= 1).
//   largest sum of prefix mex: put the distinct values in increasing order first, the repeats after.
//   mex of a[l..r], offline: sweep r, last[v] = last position of v; answer = smallest v with last[v] < l (min segment tree, walk down).
// GAMES. Not sure? Brute force win/lose for small n, print, read the pattern (period, parity, n mod something).
//   Nim (take any amount from one pile, last move wins): first player wins exactly when the xor of the piles != 0.
//   take 1..k from one pile: a pile is worth n mod (k+1); one pile loses exactly when (k+1) divides n. Several games at once: xor the Grundy values.
//   last move LOSES (misere Nim): same rule as Nim, except when every pile is 0 or 1: then first wins exactly when the number of 1-piles is even.
//   staircase (move coins one step down, step 0 is the floor): only the odd steps count; xor them.
//   the number of moves is fixed whatever anyone does: only its parity matters (count the moves, do not play).
//   mirror: second player copies when the position is symmetric; first player takes the centre, then copies. Also: a move that hands
//   the opponent the same position (strategy stealing) shows the first player cannot lose.
// SWAPS AND INVARIANTS. Fewest swaps of any two to sort = n - (number of cycles); fewest swaps of NEIGHBOURS = inversions; both have the
//   same parity, and every swap flips it: an operation made of an even number of swaps (3-cycle, reverse 4k or 4k+1 long) keeps the parity.
//   Try in this order: sum, sum mod 2 or mod k, xor, parity of inversions, count of some kind (odd numbers, 1s, breakpoints a[i] != a[i+1]),
//   max / min, gcd of everything, multiset of values, multiset on even places vs odd places (swaps at distance 2 keep these apart).
//   "Can A become B?": find what never changes, show it is equal for both, then show everything with the same value is reachable.
// BUILD IT (print any). Try: identity, reversed, shift by one, odds then evens, low-high-low-high (1, n, 2, n-1, ...), blocks of size sqrt n,
//   put the extreme first, powers of two, all equal except one. Small n by brute force shows which. Remember n = 1, 2, 3 and the -1 cases.
// GREEDY SHAPES. Intervals: most disjoint ones = sort by RIGHT end, take whenever it fits. Deadlines: sort by deadline, push each job, if over the
//   limit pop the worst from a heap (regret). Pairing: smallest with largest (limit on a pair sum) or sorted neighbours (small differences).
//   Order of jobs: compare two NEIGHBOURS a, b in both orders, sort by that rule (exchange). Cheapest that still works: sweep and keep a heap of
//   what is available now. Big to small: settle the largest element first, it has the fewest choices. Always test the greedy on a brute force.
// STUCK? 1 read the limits again (n <= 20 masks, n <= 5000 n^2, sum of values small: dp on the sum, answer <= 60: loop it)  2 solve n = 1, 2, 3
//   by hand, then brute force and print a table  3 sort it; does order matter at all?  4 parity, sum, xor  5 look at the largest / smallest /
//   first / last element: what is forced?  6 go backwards (last operation, reverse time)  7 fix one thing (an index, the answer, the max)
//   and loop over it  8 binary search the answer  9 count the opposite (all minus bad)  10 prefix sums: turn a range into two points
//   11 one object at a time: who contributes what (4c)  12 bound first (it can never beat X), then try to reach X.

// ---------------- 15. main -----------------------------------------
void solve() {
    // read input, solve one test case, print the answer
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t = 1;
    cin >> t;            // delete if there is only one test case
    while (t--) solve();
    return 0;
}

