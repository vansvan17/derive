#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long S;
    cin >> n >> S;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long sum = 0;
    int best = n + 1;                      // n + 1 means "no stretch found yet"
    for (int l = 0, r = 0; r < n; r++) {
        sum += a[r];                       // the new number enters
        while (sum >= S) {                 // >= : a sum equal to S is good
            best = min(best, r - l + 1);   // record BEFORE l moves
            sum -= a[l++];
        }
    }
    cout << (best > n ? 0 : best) << "\n"; // nothing found: print 0
    return 0;
}
