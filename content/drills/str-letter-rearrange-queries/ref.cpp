#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    string s;
    cin >> n >> q >> s;
    vector<vector<int>> pre(26, vector<int>(n + 1, 0));   // pre[c][i] = copies of letter c among the first i
    for (int i = 1; i <= n; i++) {
        for (int c = 0; c < 26; c++) pre[c][i] = pre[c][i - 1];
        pre[s[i - 1] - 'a'][i]++;                         // the string is 0-based, positions are 1-based
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        int distinct = 0, odd = 0;
        for (int c = 0; c < 26; c++) {
            int k = pre[c][r] - pre[c][l - 1];            // copies inside l..r
            if (k > 0) distinct++;
            if (k % 2 == 1) odd++;
        }
        cout << distinct << " " << (odd <= 1 ? "YES" : "NO") << "\n";   // at most one odd letter, odd or even length
    }
    return 0;
}
