#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long sum = 0, best = LLONG_MIN;   // not 0: every sum may be negative
    for (int r = 0; r < n; r++) {
        sum += a[r];                       // the new number enters
        if (r >= k) sum -= a[r - k];       // the number k steps back leaves
        if (r >= k - 1) best = max(best, sum);   // only a full window counts
    }
    cout << best << "\n";
    return 0;
}
