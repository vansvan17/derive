#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, W, t;
    cin >> n >> W >> t;
    vector<long long> dp(W + 1, 0);                // dp[c] = best value with weight at most c
    for (int i = 0; i < n; i++) {
        long long w, v;
        cin >> w >> v;
        if (t == 1) {
            for (long long c = W; c >= w; c--)     // DOWN: dp[c - w] is still "before this item"
                dp[c] = max(dp[c], dp[c - w] + v);
        } else {
            for (long long c = w; c <= W; c++)     // UP: dp[c - w] may already hold this item
                dp[c] = max(dp[c], dp[c - w] + v);
        }
    }
    cout << dp[W] << "\n";
    return 0;
}
