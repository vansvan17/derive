#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1000000007;
    int n, S, m;
    cin >> n >> S >> m;
    vector<long long> c(n);
    for (auto &x : c) cin >> x;
    vector<int> dp(S + 1, 0);
    dp[0] = 1;                                     // one way to pay nothing
    if (m == 0) {
        for (int k = 0; k < n; k++)                // kind outside: each combination counted once
            for (long long s = c[k]; s <= S; s++)
                dp[s] = (dp[s] + dp[s - c[k]]) % MOD;
    } else {
        for (int s = 1; s <= S; s++)               // sum outside: every order counted
            for (int k = 0; k < n; k++)
                if (c[k] <= s) dp[s] = (dp[s] + dp[s - c[k]]) % MOD;
    }
    cout << dp[S] << "\n";
    return 0;
}
