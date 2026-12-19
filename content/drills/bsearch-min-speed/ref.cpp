#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        long long M;
        cin >> n >> M;
        vector<long long> p(n);                      // fresh for every test case
        long long lo = 1, hi = 1;                    // lo = 1: speed 0 would divide by 0
        for (auto &v : p) {
            cin >> v;
            hi = max(hi, v);                         // at hi every document takes 1 minute
        }
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            long long minutes = 0;                   // up to 10^14: long long
            for (long long v : p) minutes += (v + mid - 1) / mid;   // ceil(v / mid)
            if (minutes <= M) hi = mid;              // fast enough: keep mid, try slower
            else lo = mid + 1;
        }
        cout << lo << "\n";
    }
    return 0;
}
