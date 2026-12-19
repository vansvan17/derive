#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> c(n);
    for (auto &v : c) cin >> v;
    sort(c.begin(), c.end());                         // input is unsorted
    vector<long long> pre(n + 1, 0);                  // pre[i] = sum of the i cheapest
    for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + c[i];
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            long long L, R;
            cin >> L >> R;
            int lo = lower_bound(c.begin(), c.end(), L) - c.begin();  // first price >= L
            int hi = upper_bound(c.begin(), c.end(), R) - c.begin();  // first price > R
            cout << pre[hi] - pre[lo] << "\n";                        // block [lo, hi)
        } else {
            long long B;
            cin >> B;
            // first i with pre[i] > B, minus one: the most items with pre[i] <= B
            int k = upper_bound(pre.begin(), pre.end(), B) - pre.begin() - 1;
            cout << k << "\n";
        }
    }
    return 0;
}
