#include <bits/stdc++.h>
using namespace std;

const long long P = 998244353;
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
    vector<long long> fact(N + 1), invfact(N + 1);       // built once for all plans
    fact[0] = 1;
    for (int i = 1; i <= N; i++) fact[i] = fact[i - 1] * i % P;
    invfact[N] = power(fact[N], P - 2);
    for (int i = N; i >= 1; i--) invfact[i - 1] = invfact[i] * i % P;
    int t;
    cin >> t;
    while (t--) {
        int g;
        cin >> g;
        long long ways = 1;                              // reset for every plan
        for (int j = 0; j < g; j++) {
            int n, k;
            cin >> n >> k;                               // always read the class, even when ways is 0
            if (k > n) ways = 0;                         // no way: and n - k must not be used as an index
            else ways = ways * (fact[n] * invfact[k] % P * invfact[n - k] % P) % P;
        }
        cout << ways << "\n";
    }
    return 0;
}
