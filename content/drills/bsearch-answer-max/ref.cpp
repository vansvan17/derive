#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long k;
    cin >> n >> k;
    vector<long long> a(n);
    long long mx = 0;
    for (auto &v : a) {
        cin >> v;
        mx = max(mx, v);
    }
    long long lo = 0, hi = mx;                    // lo passes (0 = nothing), answer <= hi
    while (lo < hi) {
        long long mid = lo + (hi - lo + 1) / 2;   // round UP: mid > lo, mid >= 1
        long long pieces = 0;                     // can be 10^14: long long
        for (long long v : a) pieces += v / mid;
        if (pieces >= k) lo = mid;                // mid passes: answer is mid or more
        else hi = mid - 1;                        // mid fails: answer is below mid
    }
    cout << lo << "\n";
    return 0;
}
