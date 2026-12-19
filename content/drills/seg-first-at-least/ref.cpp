#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    int sz = 1;
    while (sz < n) sz *= 2;                                  // power of two >= n
    vector<ll> mx(2 * sz, 0);                                // padding leaves stay 0
    for (int i = 0; i < n; i++) cin >> mx[sz + i];
    for (int k = sz - 1; k >= 1; k--) mx[k] = max(mx[2 * k], mx[2 * k + 1]);
    auto change = [&](int leaf, ll d) {                      // leaf += d, then fix all parents
        mx[leaf] += d;
        for (int k = leaf / 2; k >= 1; k /= 2) mx[k] = max(mx[2 * k], mx[2 * k + 1]);
    };
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            ll x;
            cin >> x;
            if (mx[1] < x) { cout << 0 << "\n"; continue; }  // nobody has enough: check the root
            int k = 1;
            while (k < sz) k = (mx[2 * k] >= x) ? 2 * k : 2 * k + 1;   // prefer the left child
            cout << k - sz + 1 << "\n";                      // leaf k is room k - sz + 1
            change(k, -x);
        } else {
            int i;
            ll y;
            cin >> i >> y;
            change(sz + i - 1, y);
        }
    }
    return 0;
}
