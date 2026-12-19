#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> g;
int depthOf(int u, int parent) {                        // one call per node on the path: 5 million deep on a chain
    int best = 0;
    for (int v : g[u]) if (v != parent) best = max(best, depthOf(v, u) + 1);
    return best;
}

int main() {
    int n;
    cin >> n;
    g.assign(n + 1, {});
    for (int i = 2; i <= n; i++) { g[i - 1].push_back(i); g[i].push_back(i - 1); }
    cout << depthOf(1, 0) << "\n";
}
