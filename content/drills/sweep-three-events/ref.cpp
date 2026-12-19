#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, m;
        cin >> n >> m;
        vector<long long> v(n);
        vector<tuple<long long, int, int>> ev;     // (position, kind, id): kind 0 = lamp on, 1 = walker, 2 = lamp off
        for (int i = 0; i < n; i++) {
            long long l, r;
            cin >> l >> r >> v[i];
            ev.emplace_back(l, 0, i);
            ev.emplace_back(r, 2, i);              // closed segment: still on at r, so "off" sorts AFTER walkers
        }
        for (int j = 0; j < m; j++) {
            long long x;
            cin >> x;
            ev.emplace_back(x, 1, j);
        }
        sort(ev.begin(), ev.end());                // by position, then kind 0 < 1 < 2
        vector<long long> cnt(m), sum(m);          // answers, indexed by the walker's INPUT position
        long long c = 0, s = 0;                    // lamps on now, their brightness (up to 5*10^13)
        for (auto &e : ev) {
            int kind = get<1>(e), id = get<2>(e);
            if (kind == 0) { c++; s += v[id]; }
            else if (kind == 2) { c--; s -= v[id]; }
            else { cnt[id] = c; sum[id] = s; }
        }
        for (int j = 0; j < m; j++) cout << cnt[j] << " " << sum[j] << "\n";
    }
    return 0;
}
