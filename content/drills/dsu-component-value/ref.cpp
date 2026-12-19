#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, q;
        cin >> n >> q;
        vector<int> p(n + 1), sz(n + 1, 1);              // fresh for every test case
        vector<ll> sum(n + 1), mn(n + 1);
        iota(p.begin(), p.end(), 0);
        for (int i = 1; i <= n; i++) { cin >> sum[i]; mn[i] = sum[i]; }   // min starts at g[i]
        auto find = [&](int x) {
            int r = x;
            while (p[r] != r) r = p[r];
            while (p[x] != r) { int y = p[x]; p[x] = r; x = y; }
            return r;
        };
        while (q--) {
            int type, a;
            cin >> type >> a;
            if (type == 1) {
                int b;
                cin >> b;
                int ra = find(a), rb = find(b);
                if (ra == rb) continue;                  // same island: no double counting
                if (sz[ra] < sz[rb]) swap(ra, rb);       // ra = new root from here on
                p[rb] = ra;
                sz[ra] += sz[rb];                        // keep the three values at the NEW root
                sum[ra] += sum[rb];
                mn[ra] = min(mn[ra], mn[rb]);
            } else {
                int r = find(a);
                cout << sum[r] << " " << mn[r] << " " << sz[r] << "\n";
            }
        }
    }
    return 0;
}
