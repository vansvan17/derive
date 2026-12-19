#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1000000007;
    int n, a, b, k;
    cin >> n >> a >> b >> k;
    vector<char> broken(n + 1, 0);
    for (int i = 0; i < k; i++) { int x; cin >> x; broken[x] = 1; }
    vector<int> dp(n + 1, 0), P(n + 2, 0);         // P[k] = dp[0] + ... + dp[k-1]
    dp[0] = 1;
    P[1] = 1;
    for (int i = 1; i <= n; i++) {
        int hi = i - a, lo = max(0, i - b);        // stones j in [lo, hi] can jump to i
        if (!broken[i] && hi >= 0)
            dp[i] = ((P[hi + 1] - P[lo]) % MOD + MOD) % MOD;   // never leave a negative remainder
        P[i + 1] = (P[i] + dp[i]) % MOD;           // a broken stone adds 0 here
    }
    cout << dp[n] << "\n";
    return 0;
}
