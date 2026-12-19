#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    long long k;
    cin >> n >> m >> k;
    vector<long long> a(n), b(m);
    for (auto &v : a) cin >> v;
    for (auto &v : b) cin >> v;
    sort(b.begin(), b.end());                      // only b has to be sorted
    long long lo = *min_element(a.begin(), a.end()) + b.front();
    long long hi = *max_element(a.begin(), a.end()) + b.back();
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;        // not (lo + hi) / 2: negative values
        long long cnt = 0;                         // pairs with sum <= mid, up to 2.5 * 10^9
        for (long long v : a)
            cnt += upper_bound(b.begin(), b.end(), mid - v) - b.begin();
        if (cnt >= k) hi = mid;                    // mid may be the k-th: keep it
        else lo = mid + 1;                         // fewer than k sums are <= mid
    }
    cout << lo << "\n";
    return 0;
}
