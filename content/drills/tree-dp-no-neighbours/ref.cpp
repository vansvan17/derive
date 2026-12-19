#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> take(n + 1), skip(n + 1);
    for (int i = 1; i <= n; i++) cin >> take[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> par(n + 1), order = {1};
    for (int i = 0; i < (int)order.size(); i++)
        for (int u = order[i], k = 0; k < (int)adj[u].size(); k++)
            if (int v = adj[u][k]; v != par[u]) {
                par[v] = u;
                order.push_back(v);
            }
    for (int i = n - 1; i > 0; i--) {              // children first
        int c = order[i], u = par[c];
        take[u] += skip[c];
        skip[u] += max(take[c], skip[c]);
    }
    cout << max(take[1], skip[1]) << "\n";
}
