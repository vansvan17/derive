#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long ans = 0;
    for (int b = 0; b < 30; b++) {                       // values are below 2^30: bits 0..29
        long long ones = 0;                              // long long: ones * zeros reaches 2.5*10^9
        for (long long x : a) ones += (x >> b) & 1;
        long long zeros = n - ones;
        ans += ones * zeros * (1LL << b);                // each (one, zero) pair has this bit set in the xor
    }
    cout << ans << "\n";
    return 0;
}
