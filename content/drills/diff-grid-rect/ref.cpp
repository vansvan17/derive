#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<long long>> d(n + 2, vector<long long>(m + 2, 0));   // room for row n + 1, column m + 1
    while (q--) {
        int r1, c1, r2, c2;
        long long v;
        cin >> r1 >> c1 >> r2 >> c2 >> v;
        d[r1][c1] += v;
        d[r1][c2 + 1] -= v;                // the corner pairs: + - / - +
        d[r2 + 1][c1] -= v;
        d[r2 + 1][c2 + 1] += v;            // cancelled twice above, so put it back once
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            d[i][j] += d[i - 1][j] + d[i][j - 1] - d[i - 1][j - 1];   // 2D prefix sum, in place
            cout << d[i][j] << (j < m ? ' ' : '\n');
        }
    }
    return 0;
}
