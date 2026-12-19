#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> sum(n + 1);
    for (int i = 1; i <= n; i++) cin >> sum[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> par(n + 1), dep(n + 1), size(n + 1, 1), order = {1};
    for (int i = 0; i < (int)order.size(); i++) {  // the order is its own queue
        int u = order[i];
        for (int v : adj[u])
            if (v != par[u]) {
                par[v] = u;
                dep[v] = dep[u] + 1;
                order.push_back(v);
            }
    }
    for (int i = n - 1; i > 0; i--) {              // children before parents, root left out
        int u = order[i];
        size[par[u]] += size[u];
        sum[par[u]] += sum[u];
    }
    for (int i = 1; i <= n; i++) cout << dep[i] << " " << size[i] << " " << sum[i] << "\n";
}
