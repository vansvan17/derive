#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1000000007;
    int R, C;
    cin >> R >> C;
    vector<string> g(R);
    for (auto &row : g) cin >> row;
    vector<vector<int>> dp(R, vector<int>(C, 0));  // blocked cells simply stay 0
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++) {
            if (g[i][j] == '#') continue;          // check blocked BEFORE the start base case
            if (i == 0 && j == 0) { dp[i][j] = 1; continue; }
            long long v = 0;
            if (i > 0) v += dp[i - 1][j];          // from above (not in the first row)
            if (j > 0) v += dp[i][j - 1];          // from the left (not in the first column)
            dp[i][j] = v % MOD;
        }
    cout << dp[R - 1][C - 1] << "\n";
    return 0;
}
