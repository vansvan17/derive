#include <bits/stdc++.h>
using namespace std;

const long long P = 1000000007;
const int N = 1000000;

long long power(long long a, long long b) {
    long long res = 1;
    for (a %= P; b > 0; b >>= 1, a = a * a % P)
        if (b & 1) res = res * a % P;
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<long long> fact(N + 1), inv(N + 1);          // size N + 1: index N is used
    fact[0] = 1;
    for (int i = 1; i <= N; i++) fact[i] = fact[i - 1] * i % P;
    inv[N] = power(fact[N], P - 2);                      // one Fermat inverse only
    for (int i = N; i >= 1; i--) inv[i - 1] = inv[i] * i % P;   // walk down: 1/(i-1)! = i / i!
    int q;
    cin >> q;
    while (q--) {
        int n, r;
        cin >> n >> r;
        if (r > n) { cout << 0 << "\n"; continue; }      // also protects the index n - r
        cout << fact[n] * inv[r] % P * inv[n - r] % P << "\n";
    }
    return 0;
}
