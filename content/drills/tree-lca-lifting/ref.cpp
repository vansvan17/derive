#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> adj(n + 1);
    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    const int L = 18;
    vector<vector<int>> up(L, vector<int>(n + 1, 1));
    vector<int> dep(n + 1), order = {1};
    for (int i = 0; i < (int)order.size(); i++) {
        int u = order[i];
        for (int v : adj[u])
            if (v != up[0][u]) {
                up[0][v] = u;
                dep[v] = dep[u] + 1;
                order.push_back(v);
            }
    }
    for (int j = 1; j < L; j++)
        for (int v = 1; v <= n; v++) up[j][v] = up[j - 1][up[j - 1][v]];
    auto lca = [&](int u, int v) {
        if (dep[u] < dep[v]) swap(u, v);
        int diff = dep[u] - dep[v];
        for (int j = 0; j < L; j++)
            if (diff >> j & 1) u = up[j][u];
        if (u == v) return u;
        for (int j = L - 1; j >= 0; j--)
            if (up[j][u] != up[j][v]) { u = up[j][u]; v = up[j][v]; }
        return up[0][u];
    };
    while (q--) {
        int u, v;
        cin >> u >> v;
        int w = lca(u, v);
        cout << w << " " << dep[u] + dep[v] - 2 * dep[w] << "\n";
    }
}
