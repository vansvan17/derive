#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int m;
        long long k;
        cin >> m >> k;
        vector<pair<long long, long long>> st;        // (colour, count), new for every corridor
        while (m--) {
            long long c, len;
            cin >> c >> len;
            if (!st.empty() && st.back().first == c) {
                st.back().second = (st.back().second + len) % k;   // merge, groups of k vanish
                if (st.back().second == 0) st.pop_back();          // never keep a count of 0
            } else if (len % k != 0) {
                st.push_back({c, len % k});           // a new group is reduced too
            }
        }
        long long total = 0;
        for (auto &g : st) total += g.second;
        cout << total << "\n" << st.size() << "\n";
        for (auto &g : st) cout << g.first << " " << g.second << "\n";
    }
    return 0;
}
