#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> a(n);
    for (auto &v : a) cin >> v;
    while (q--) {
        long long x;
        cin >> x;
        int lo = 0, hi = n;               // answer in [lo, hi]; hi = n means none
        while (lo < hi) {                 // before lo: all < x. from hi on: all >= x
            int mid = lo + (hi - lo) / 2; // mid < hi, so a[mid] exists
            if (a[mid] >= x) hi = mid;    // mid could be the answer: keep it
            else lo = mid + 1;            // mid is too small: drop it
        }
        cout << lo + 1 << "\n";           // 1-based, n + 1 when none
    }
    return 0;
}
