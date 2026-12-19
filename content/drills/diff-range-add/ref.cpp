#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> a(n + 1), d(n + 2, 0);   // d has room for index n + 1
    for (int i = 1; i <= n; i++) cin >> a[i];
    while (q--) {
        int l, r;
        long long v;
        cin >> l >> r >> v;
        d[l] += v;                             // from l on, v is added...
        d[r + 1] -= v;                         // ...and from r + 1 on it is taken away again
    }
    long long run = 0;                         // total added at the current position
    for (int i = 1; i <= n; i++) {
        run += d[i];                           // carried over, never reset
        cout << a[i] + run << (i < n ? ' ' : '\n');
    }
    return 0;
}
