#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, k;
        cin >> n >> k;
        vector<long long> a(n);                      // fresh for every test case
        long long lo = 0, hi = 0;
        for (auto &v : a) {
            cin >> v;
            lo = max(lo, v);                         // a trip must hold the heaviest box
            hi += v;                                 // one trip with everything
        }
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            int trips = 1;                           // the first trip is already open
            long long load = 0;
            for (long long v : a) {
                if (load + v > mid) {                // v does not fit: new trip
                    trips++;
                    load = 0;
                }
                load += v;                           // v goes on the (new or old) trip
            }
            if (trips <= k) hi = mid;                // limit mid works: try smaller
            else lo = mid + 1;                       // too many trips: need more
        }
        cout << lo << "\n";
    }
    return 0;
}
