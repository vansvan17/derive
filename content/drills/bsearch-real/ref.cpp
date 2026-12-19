#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    double k;
    cin >> n >> k;
    vector<double> a(n);
    double mx = 0;
    for (auto &v : a) {
        cin >> v;
        mx = max(mx, v);
    }
    double lo = 0, hi = mx;                    // lo passes, hi is an upper limit
    for (int it = 0; it < 100; it++) {         // fixed rounds, no eps test
        double mid = (lo + hi) / 2;
        double pieces = 0;                     // double: may exceed 2^31
        for (double v : a) pieces += floor(v / mid);
        if (pieces >= k) lo = mid;             // passes: the answer is >= mid
        else hi = mid;                         // fails: the answer is < mid
    }
    cout << (long long)floor(lo * 1000 + 0.5) << "\n";  // round, lo may sit a hair below
    return 0;
}
