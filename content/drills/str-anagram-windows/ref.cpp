#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s, p;
    cin >> s >> p;
    int n = s.size(), m = p.size();
    vector<int> need(26, 0), have(26, 0);
    for (char c : p) need[c - 'a']++;
    int ans = 0;
    for (int i = 0; i < n; i++) {
        have[s[i] - 'a']++;                          // s[i] enters the window
        if (i >= m) have[s[i - m] - 'a']--;          // s[i-m] leaves: window is [i-m+1, i]
        if (i >= m - 1 && have == need) ans++;       // first full window ends at i = m-1
    }
    cout << ans << "\n";                             // m > n never counts: prints 0
    return 0;
}
