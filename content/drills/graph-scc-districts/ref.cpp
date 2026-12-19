#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> adj(n + 1), rev(n + 1);
    while (m--) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        rev[v].push_back(u);
    }
    vector<char> seen(n + 1);
    vector<int> order;
    function<void(int)> dfs = [&](int u) {
        seen[u] = 1;
        for (int v : adj[u])
            if (!seen[v]) dfs(v);
        order.push_back(u);                        // finished
    };
    for (int i = 1; i <= n; i++)
        if (!seen[i]) dfs(i);
    fill(seen.begin(), seen.end(), 0);
    int cnt = 0, big = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (seen[order[i]]) continue;
        cnt++;
        int size = 0;
        vector<int> st = {order[i]};
        seen[order[i]] = 1;
        while (!st.empty()) {
            int u = st.back();
            st.pop_back();
            size++;
            for (int v : rev[u])
                if (!seen[v]) { seen[v] = 1; st.push_back(v); }
        }
        big = max(big, size);
    }
    cout << cnt << " " << big << "\n";
}
