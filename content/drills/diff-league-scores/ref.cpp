#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, q;
        long long H;
        cin >> n >> q >> H;
        vector<long long> d(n + 2, 0);         // fresh and zero for each league, size n + 2 only
        while (q--) {
            int l, r;
            long long v;
            cin >> l >> r >> v;
            d[l] += v;
            d[r + 1] -= v;                     // r + 1 can be n + 1: the array has room
        }
        long long run = 0, sum = 0, best = LLONG_MIN;
        int who = 0, above = 0;
        for (int i = 1; i <= n; i++) {
            run += d[i];                       // score of player i
            sum += run;
            if (run > H) above++;              // strictly more than H
            if (run > best) { best = run; who = i; }   // strict: ties keep the first player
        }
        cout << above << " " << best << " " << who << " " << sum << "\n";
    }
    return 0;
}
