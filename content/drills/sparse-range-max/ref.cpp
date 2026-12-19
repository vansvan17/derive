#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> lg(n + 1, 0);
    for (int x = 2; x <= n; x++) lg[x] = lg[x / 2] + 1;           // floor(log2(x))
    vector<vector<int>> st(lg[n] + 1, vector<int>(n));           // levels 0 .. lg[n]
    for (auto &x : st[0]) cin >> x;
    for (int j = 1; j <= lg[n]; j++)                              // level j needs level j-1
        for (int i = 0; i + (1 << j) <= n; i++)                   // blocks that fit: i + 2^j <= n
            st[j][i] = max(st[j - 1][i], st[j - 1][i + (1 << (j - 1))]);
    while (q--) {
        int l, r;
        cin >> l >> r;
        l--; r--;                                                 // to 0-based
        int k = lg[r - l + 1];
        cout << max(st[k][l], st[k][r - (1 << k) + 1]) << "\n";   // second block ends at r
    }
    return 0;
}
