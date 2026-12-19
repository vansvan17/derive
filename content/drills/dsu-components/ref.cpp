#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> p(n + 1), sz(n + 1, 1);
    iota(p.begin(), p.end(), 0);
    auto find = [&](int x) {
        int r = x;
        while (p[r] != r) r = p[r];                    // walk up to the root
        while (p[x] != r) { int nx = p[x]; p[x] = r; x = nx; }  // flatten the path
        return r;
    };
    int groups = n, big = 1;
    while (m--) {
        int u, v;
        cin >> u >> v;
        u = find(u); v = find(v);                      // from here on u, v are ROOTS
        if (u != v) {                                  // same root: nothing changes
            if (sz[u] < sz[v]) swap(u, v);             // u is the bigger root
            p[v] = u;
            sz[u] += sz[v];                            // size lives at the new root
            groups--;
            big = max(big, sz[u]);
        }
        cout << groups << " " << big << "\n";          // a line for every event
    }
    return 0;
}
