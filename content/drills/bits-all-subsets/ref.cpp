#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long cap;
    cin >> n >> cap;
    vector<long long> w(n), v(n);
    for (int i = 0; i < n; i++) cin >> w[i] >> v[i];
    long long best = 0;                            // the empty subset is allowed
    for (int mask = 0; mask < (1 << n); mask++) {  // all 2^n subsets, the full one included
        long long sw = 0, sv = 0;                  // long long: sums reach 2*10^10
        for (int i = 0; i < n; i++)
            if ((mask >> i) & 1) {                 // bit i set: item i is in (use 1LL << i if i can be >= 31)
                sw += w[i];
                sv += v[i];
            }
        if (sw <= cap) best = max(best, sv);
    }
    cout << best << "\n";
    return 0;
}
