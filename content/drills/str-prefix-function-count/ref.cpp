#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string p, t;
    cin >> p >> t;
    int m = p.size();
    string s = p + '#' + t;                  // '#' is in neither string: no match runs past it
    int n = s.size();
    vector<int> pi(n, 0);                    // pi[i] = longest proper border of s[0..i]
    int cnt = 0;
    for (int i = 1; i < n; i++) {
        int k = pi[i - 1];
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];   // while, not if; fall back to pi[k-1]
        if (s[i] == s[k]) k++;
        pi[i] = k;
        if (k == m) cnt++;                   // a whole copy of p ends at i (copies may overlap)
    }
    cout << cnt << "\n";
    return 0;
}
