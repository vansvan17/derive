#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<int> a(n), cnt(100001, 0);
    for (auto &x : a) cin >> x;
    int diff = 0, best = 0;
    for (int l = 0, r = 0; r < n; r++) {
        if (cnt[a[r]]++ == 0) diff++;          // a value appears for the first time
        while (diff > k) {                     // while, not if
            if (--cnt[a[l++]] == 0) diff--;    // only a count reaching 0 lowers diff
        }
        best = max(best, r - l + 1);
    }
    cout << best << "\n";
    return 0;
}
