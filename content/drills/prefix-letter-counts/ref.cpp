#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    string s;
    cin >> n >> q >> s;
    vector<array<int, 26>> p(n + 1);
    p[0].fill(0);                            // row 0: the empty prefix
    for (int i = 1; i <= n; i++) {
        p[i] = p[i - 1];                     // start from the previous row
        p[i][s[i - 1] - 'a']++;              // s is 0-based, i is 1-based
    }
    while (q--) {
        int l, r;
        char c;
        cin >> l >> r >> c;
        cout << p[r][c - 'a'] - p[l - 1][c - 'a'] << "\n";   // l - 1, not l
    }
    return 0;
}
