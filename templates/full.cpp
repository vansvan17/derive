// =====================================================================
// Contest template, A to Z. Copy the whole file, delete what you don't use.
// Sections: 1 basics  2 mod maths  3 primes and divisors  4 gcd tools
//           4b counting (Pascal, big n, Lucas, Catalan, Stirling, IE, ...)
//           5 big primes  6 bits  7 prefix sums  8 binary search
//           9 sparse table  10 Fenwick  11 Mo's order  12 strings
//           13 matrix power  14 hashing and random  15 main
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
ll power(ll a, ll e, ll m = MOD) {
    ll r = 1; a %= m; if (a < 0) a += m;
    while (e > 0) { if (e & 1) r = r * a % m; a = a * a % m; e >>= 1; }
    return r;
}
// inverse mod a PRIME m (Fermat)
ll inv(ll a, ll m = MOD) { return power(a, m - 2, m); }

// factorials up to N for nCr; call initFact(n) once
vector<ll> fct, ifct;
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

// ---------------- 3. primes and divisors ---------------------------
// spf[x] = smallest prime factor of x, for x <= n; primes = all primes <= n
vector<int> spf, primes;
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
vector<pii> factorSpf(int x) {
    vector<pii> f;
    while (x > 1) { int p = spf[x], e = 0; while (x % p == 0) { x /= p; e++; } f.push_back({p, e}); }
    return f;
}
// factorisation of any x up to ~1e12 by trial division to sqrt(x)
vector<pll> factorTrial(ll x) {
    vector<pll> f;
    for (ll p = 2; p * p <= x; p++)
        if (x % p == 0) { ll e = 0; while (x % p == 0) { x /= p; e++; } f.push_back({p, e}); }
    if (x > 1) f.push_back({x, 1});
    return f;
}
// all divisors of x, unsorted, in O(sqrt x)
vector<ll> divisors(ll x) {
    vector<ll> d;
    for (ll i = 1; i * i <= x; i++) if (x % i == 0) { d.push_back(i); if (i != x / i) d.push_back(x / i); }
    return d;
}
// Euler phi of x (how many 1..x are coprime to x)
ll phi(ll x) {
    ll r = x;
    for (auto [p, e] : factorTrial(x)) r = r / p * (p - 1);
    return r;
}
// divisor lists for every number up to n (harmonic loop, n log n)
vector<vector<int>> allDivisors(int n) {
    vector<vector<int>> d(n + 1);
    for (int i = 1; i <= n; i++) for (int j = i; j <= n; j += i) d[j].push_back(i);
    return d;
}

// ---------------- 4. gcd tools -------------------------------------
// extended gcd: returns g = gcd(a, b) and sets x, y with a*x + b*y = g
ll exgcd(ll a, ll b, ll &x, ll &y) {
    if (b == 0) { x = 1; y = 0; return a; }
    ll x1, y1, g = exgcd(b, a % b, x1, y1);
    x = y1; y = x1 - (a / b) * y1;
    return g;
}
// inverse of a mod m for ANY m with gcd(a, m) = 1; -1 if none
ll invAny(ll a, ll m) {
    ll x, y; ll g = exgcd(((a % m) + m) % m, m, x, y);
    if (g != 1) return -1;
    return ((x % m) + m) % m;
}
// CRT: x = r1 mod m1, x = r2 mod m2 -> {x, lcm}, or {-1, -1} if no solution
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
vector<vector<ll>> pascal(int n, ll m = MOD) {
    vector<vector<ll>> c(n + 1, vector<ll>(n + 1, 0));
    for (int i = 0; i <= n; i++) { c[i][0] = 1 % m; for (int j = 1; j <= i; j++) c[i][j] = (c[i - 1][j - 1] + c[i - 1][j]) % m; }
    return c;
}
// nCr for huge n (up to 1e18) and small k (up to ~1e6), prime MOD: O(k)
ll Cbig(ll n, ll k) {
    if (k < 0 || k > n) return 0;
    ll num = 1, den = 1;
    for (ll i = 0; i < k; i++) { num = num * ((n - i) % MOD) % MOD; den = den * ((i + 1) % MOD) % MOD; }
    return num * inv(den) % MOD;
}
// Lucas: nCr mod a SMALL prime p, n and k up to 1e18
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
ll multinomial(const vector<int>& cnt) {
    int n = 0; ll r = 1;
    for (int c : cnt) { n += c; r = r * ifct[c] % MOD; }
    return r * fct[n] % MOD;
}
// Catalan: balanced bracket strings of length 2n, binary trees with n nodes, ...
ll catalan(int n) { return C(2 * n, n) * inv(n + 1) % MOD; }
// paths in a grid from (0,0) to (a,b) moving right/up: C(a+b, a)
// paths that never go above the diagonal (reflection): C(a+b, a) - C(a+b, a+1)
ll ballot(int a, int b) { return (C(a + b, a) - C(a + b, a + 1) + MOD) % MOD; }  // a rights >= b ups

// derangements: permutations with no fixed point; D[0]=1, D[1]=0, D[n]=(n-1)(D[n-1]+D[n-2])
vector<ll> derangements(int n) {
    vector<ll> d(max(2, n + 1)); d[0] = 1; d[1] = 0;
    for (int i = 2; i <= n; i++) d[i] = (ll)(i - 1) % MOD * ((d[i - 1] + d[i - 2]) % MOD) % MOD;
    return d;
}
// Stirling 2nd kind S[n][k]: split n labelled items into k non-empty unlabelled groups, O(n^2)
vector<vector<ll>> stirling2(int n) {
    vector<vector<ll>> s(n + 1, vector<ll>(n + 1, 0)); s[0][0] = 1;
    for (int i = 1; i <= n; i++) for (int k = 1; k <= i; k++) s[i][k] = (s[i - 1][k - 1] + (ll)k * s[i - 1][k]) % MOD;
    return s;
}
// onto (surjective) maps from n labelled items onto k labelled boxes, by inclusion-exclusion, O(k log n)
// = k! * S(n, k). Needs initFact(k).
ll surjections(ll n, int k) {
    ll r = 0;
    for (int j = 0; j <= k; j++) { ll t = C(k, j) * power(k - j, n) % MOD; r = (j & 1) ? (r - t + MOD) % MOD : (r + t) % MOD; }
    return r;
}
// partitions of n into positive parts (order does not matter), O(n^2); p[5] = 7
vector<ll> partitions(int n) {
    vector<ll> p(n + 1, 0); p[0] = 1;
    for (int part = 1; part <= n; part++) for (int s = part; s <= n; s++) p[s] = (p[s] + p[s - part]) % MOD;
    return p;
}
// how many of 1..n are coprime to x: inclusion-exclusion over the distinct primes of x
// (pr = distinct primes of x, at most ~15 for x <= 1e18)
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
ll necklaces(ll n, ll k) {
    ll s = 0;
    for (ll i = 0; i < n; i++) { ll c = 1; for (ll j = 0; j < __gcd(i, n); j++) c *= k; s += c; }
    return s / n;
}
// contribution trick: sum over all subarrays of a[l..r] sum = sum of a[i] * (i+1) * (n-i) (0-indexed)
// and sum over all pairs i<j of (a[i] xor a[j]): per bit b, ones * zeros * 2^b

// ---------------- 5. big primes (64-bit Miller-Rabin) -------------
ull mulmod(ull a, ull b, ull m) { return (unsigned __int128)a * b % m; }
ull powmod(ull a, ull e, ull m) {
    ull r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; }
    return r;
}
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
// popcount: __builtin_popcountll(x); lowest set bit: x & -x;
// highest set bit index: 63 - __builtin_clzll(x)  (x > 0)
// every submask of mask (including mask, excluding 0):
//   for (int s = mask; s > 0; s = (s - 1) & mask) { ... }
// every mask's submasks over all masks costs 3^k in total.
// SOS: f[mask] = sum of a[sub] over all submasks sub of mask, k bits
vector<ll> sos(vector<ll> a, int k) {
    for (int b = 0; b < k; b++)
        for (int m = 0; m < (1 << k); m++)
            if (m >> b & 1) a[m] += a[m ^ (1 << b)];
    return a;
}

// ---------------- 7. prefix sums -----------------------------------
// 1D: p[i] = a[0] + ... + a[i-1]; sum of a[l..r] (0-indexed, inclusive) = p[r+1] - p[l]
vector<ll> prefix(const vector<ll> &a) {
    vector<ll> p(a.size() + 1, 0);
    for (size_t i = 0; i < a.size(); i++) p[i + 1] = p[i] + a[i];
    return p;
}
// 2D: P[i][j] = sum of the top-left i x j block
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
template <class F> ll firstTrue(ll lo, ll hi, F ok) {
    hi++;
    while (lo < hi) { ll mid = lo + (hi - lo) / 2; if (ok(mid)) hi = mid; else lo = mid + 1; }
    return lo;
}
// largest x with ok(x) true when ok is true...true false...false: firstTrue(lo, hi, !ok) - 1

// ---------------- 9. sparse table (min, max, gcd: O(1) query) ------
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
template <class Add, class Rem, class Ans>
vector<ll> mo(int n, vector<array<int, 3>> qs, Add add, Rem rem, Ans ans) {
    int B = max(1, (int)(n / sqrt(max<size_t>(1, qs.size()))));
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
vector<int> prefixFunction(const string &s) {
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
vector<int> findAll(const string &p, const string &t) {
    vector<int> pi = prefixFunction(p + '\1' + t), res;
    int m = p.size();
    for (int i = m + 1; i < (int)pi.size(); i++) if (pi[i] == m) res.push_back(i - 2 * m);
    return res;
}
// Z function: z[i] = longest common prefix of s and s[i..]; z[0] = 0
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

// ---------------- 13. matrix power (linear recurrences) ------------
using Mat = vector<vector<ll>>;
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

// ---------------- 14. hashing and random ---------------------------
mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
// safe hash for unordered_map<ll, int, SafeHash> (stops anti-hash tests)
struct SafeHash {
    static ull splitmix(ull x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }
    size_t operator()(ull x) const { static const ull R = chrono::steady_clock::now().time_since_epoch().count(); return splitmix(x + R); }
};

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
