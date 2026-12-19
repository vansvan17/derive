#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m, n;
    cin >> m >> n;
    vector<long long> d(m), q(n);          // long long: a distance can be 2 * 10^9
    for (auto &x : d) cin >> x;
    for (auto &x : q) cin >> x;
    long long total = 0;
    int j = 0;                             // never reset: the nearest depot only moves right
    for (int i = 0; i < n; i++) {
        while (j + 1 < m && llabs(d[j + 1] - q[i]) < llabs(d[j] - q[i])) j++;   // strict: a tie keeps the smaller
        cout << j + 1 << (i + 1 < n ? ' ' : '\n');     // 1-based
        total += llabs(d[j] - q[i]);
    }
    cout << total << "\n";
    return 0;
}
