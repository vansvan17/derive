#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> a(n, vector<int>(m));
    for (auto &row : a)
        for (auto &x : row) cin >> x;
    for (int j = 0; j < m; j++) {                   // new row j = old column j ...
        for (int i = n - 1; i >= 0; i--)            // ... read from the last old row up to the first
            cout << a[i][j] << (i > 0 ? ' ' : '\n');
    }
    return 0;
}
