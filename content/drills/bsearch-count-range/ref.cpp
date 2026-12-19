#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> a(n);
    for (auto &v : a) cin >> v;
    sort(a.begin(), a.end());                    // the input is not sorted
    while (q--) {
        long long L, R;
        cin >> L >> R;
        auto first = lower_bound(a.begin(), a.end(), L);  // first a[i] >= L
        auto past = upper_bound(a.begin(), a.end(), R);   // first a[i] > R
        cout << past - first << "\n";            // block [first, past)
    }
    return 0;
}
