#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<pair<int, int>>> adj(n + 1);
    while (m--) {
        int u, v, w;
        cin >> u >> v >> w;
        adj[u].push_back({v, w});
        adj[v].push_back({u, w});
    }
    const ll INF = 4e18;
    vector<vector<ll>> dist(n + 1, vector<ll>(k + 1, INF));
    using T = tuple<ll, int, int>;                 // price, station, coupons used
    priority_queue<T, vector<T>, greater<T>> pq;
    auto relax = [&](int v, int j, ll d) {
        if (d < dist[v][j]) {
            dist[v][j] = d;
            pq.push({d, v, j});
        }
    };
    relax(1, 0, 0);
    while (!pq.empty()) {
        auto [d, u, j] = pq.top();
        pq.pop();
        if (d > dist[u][j]) continue;
        for (auto [v, w] : adj[u]) {
            relax(v, j, d + w);
            if (j < k) relax(v, j + 1, d + w / 2);
        }
    }
    ll best = *min_element(dist[n].begin(), dist[n].end());
    cout << (best == INF ? -1 : best) << "\n";
}
