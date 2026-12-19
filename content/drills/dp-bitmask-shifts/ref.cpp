#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long INF = LLONG_MAX / 4;
    int T;
    cin >> T;
    while (T--) {
        int n;
        cin >> n;
        vector<vector<long long>> cost(n, vector<long long>(n));   // cost[t][i], both 0-based here
        for (auto &row : cost) for (auto &x : row) cin >> x;
        vector<int> need(n, 0);                    // need[i] = mask of volunteers who must come before i
        for (int i = 0; i < n; i++) {
            int q;
            cin >> q;
            while (q--) { int v; cin >> v; need[i] |= 1 << (v - 1); }   // input is 1-based
        }
        vector<long long> dp(1 << n, INF);         // fresh for every fair
        dp[0] = 0;
        for (int mask = 0; mask < (1 << n); mask++) {
            if (dp[mask] >= INF) continue;         // impossible mask: never add to INF
            int t = __builtin_popcount(mask);      // shifts 0..t-1 are done, shift t is next (0-based)
            for (int i = 0; i < n; i++) {
                if (mask >> i & 1) continue;                   // volunteer i already used
                if (cost[t][i] < 0) continue;                  // cannot work this shift
                if ((need[i] & mask) != need[i]) continue;     // a trainer has not worked yet
                int to = mask | (1 << i);
                dp[to] = min(dp[to], dp[mask] + cost[t][i]);
            }
        }
        long long ans = dp[(1 << n) - 1];
        cout << (ans >= INF ? -1 : ans) << "\n";
    }
    return 0;
}
