#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long T;
    cin >> n >> T;
    vector<long long> a(n);
    long long total = 0, mx = 0;
    for (auto &v : a) {
        cin >> v;
        total += v;
        mx = max(mx, v);
    }
    if (total < T) { cout << -1 << "\n"; return 0; }  // even the cap max(a) fails
    long long lo = 1, hi = mx;                        // hi always passes
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;           // never (lo + hi) / 2
        long long taken = 0;                          // long long: can be 10^14
        for (long long v : a) taken += min(v, mid);
        if (taken >= T) hi = mid;                     // mid passes: maybe smaller works
        else lo = mid + 1;                            // mid fails: everything <= mid fails
    }
    cout << lo << "\n";
    return 0;
}
