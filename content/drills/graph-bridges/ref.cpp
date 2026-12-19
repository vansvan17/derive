#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> adj(n + 1);
    for (int i = 1; i <= m; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back({v, i});
        adj[v].push_back({u, i});
    }
    vector<int> tin(n + 1), low(n + 1), ans;
    int timer = 0;
    function<void(int, int)> dfs = [&](int u, int from) {
        tin[u] = low[u] = ++timer;
        for (auto [v, id] : adj[u]) {
            if (id == from) continue;              // by road number, so double roads work
            if (tin[v]) {
                low[u] = min(low[u], tin[v]);
            } else {
                dfs(v, id);
                low[u] = min(low[u], low[v]);
                if (low[v] > tin[u]) ans.push_back(id);
            }
        }
    };
    for (int i = 1; i <= n; i++)
        if (!tin[i]) dfs(i, 0);
    sort(ans.begin(), ans.end());
    cout << ans.size();
    for (int x : ans) cout << " " << x;
    cout << "\n";
}
