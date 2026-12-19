#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    const int INF = INT_MAX;                       // neutral value of min: above every a[i]
    vector<int> t(2 * n, INF);                     // leaves t[n..2n-1], root t[1]
    for (int i = 0; i < n; i++) cin >> t[n + i];
    for (int k = n - 1; k >= 1; k--) t[k] = min(t[2 * k], t[2 * k + 1]);   // children first
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int i, v;
            cin >> i >> v;
            int p = i - 1 + n;                     // 1-based input -> 0-based leaf
            for (t[p] = v; p > 1; p >>= 1) t[p >> 1] = min(t[p], t[p ^ 1]);   // replace, then recompute parents
        } else {
            int l, r;
            cin >> l >> r;
            int res = INF;
            for (l = l - 1 + n, r = r + n; l < r; l >>= 1, r >>= 1) {   // half-open [l-1, r)
                if (l & 1) res = min(res, t[l++]);
                if (r & 1) res = min(res, t[--r]);
            }
            cout << res << "\n";
        }
    }
    return 0;
}
