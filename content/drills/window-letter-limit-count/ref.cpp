#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        string s;
        int m;
        cin >> s >> m;
        int n = s.size();
        int cnt[26] = {0};                 // fresh table for every test case
        long long ans = 0;                 // up to about 2 * 10^10
        for (int l = 0, r = 0; r < n; r++) {
            cnt[s[r] - 'a']++;             // new letter enters
            while (cnt[s[r] - 'a'] > m)    // only this letter can be too frequent
                cnt[s[l++] - 'a']--;       // whatever letter is at l leaves
            ans += r - l + 1;              // all starts l..r give calm stretches
        }
        cout << ans << "\n";
    }
    return 0;
}
