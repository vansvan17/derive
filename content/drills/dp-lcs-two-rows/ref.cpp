#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s, t;
    cin >> s >> t;
    int n = s.size(), m = t.size();
    vector<int> prev(m + 1, 0), cur(m + 1, 0);     // row i-1 and row i; column 0 is always 0
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (s[i - 1] == t[j - 1]) cur[j] = prev[j - 1] + 1;   // 1-based table, 0-based strings
            else cur[j] = max(prev[j], cur[j - 1]);
        }
        swap(prev, cur);                           // only after the whole row is done
    }
    cout << prev[m] << "\n";                       // the finished row is now in prev
    return 0;
}
