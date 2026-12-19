#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<int> kids(n);
        iota(kids.begin(), kids.end(), 1);          // children 1..n in clockwise order
        int pos = 0;                                // index of the holder
        for (int i = 0; i < n; i++) {
            long long a;
            cin >> a;
            int sz = kids.size();
            pos = (pos + a - 1) % sz;               // the holder counts as 1; a up to 10^12
            cout << kids[pos] << (i + 1 < n ? ' ' : '\n');
            kids.erase(kids.begin() + pos);         // the next child slides into index pos
            if (!kids.empty()) pos %= kids.size();  // leaver was last: wrap to 0
        }
    }
    return 0;
}
