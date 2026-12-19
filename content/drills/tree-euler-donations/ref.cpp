#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> par(n + 1), size(n + 1, 1), pos(n + 1), nxt(n + 1);
    for (int i = 2; i <= n; i++) cin >> par[i];
    for (int i = n; i >= 2; i--) size[par[i]] += size[i];
    pos[1] = 1;
    nxt[1] = 2;
    for (int v = 2; v <= n; v++) {
        int p = par[v];
        pos[v] = nxt[p];
        nxt[p] += size[v];                         // the next child starts after this block
        nxt[v] = pos[v] + 1;
    }
    vector<ll> t(n + 1);
    auto add = [&](int i, ll x) { for (; i <= n; i += i & -i) t[i] += x; };
    auto sum = [&](int i) { ll s = 0; for (; i > 0; i -= i & -i) s += t[i]; return s; };
    while (q--) {
        int kind, v;
        cin >> kind >> v;
        if (kind == 1) {
            ll x;
            cin >> x;
            add(pos[v], x);
        } else {
            cout << sum(pos[v] + size[v] - 1) - sum(pos[v] - 1) << "\n";
        }
    }
}
