#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, m;
        cin >> n >> m;
        vector<string> g(n);
        for (auto &row : g) cin >> row;
        vector<vector<int>> dist(n, vector<int>(m, -1));   // fresh for every test case
        queue<pair<int, int>> q;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (g[i][j] == 'A') { dist[i][j] = 0; q.push({i, j}); }   // ALL sources before the search starts
        const int dx[4] = {-1, 1, 0, 0};
        const int dy[4] = {0, 0, -1, 1};
        while (!q.empty()) {
            auto [x, y] = q.front();
            q.pop();
            for (int d = 0; d < 4; d++) {
                int nx = x + dx[d], ny = y + dy[d];
                if (nx < 0 || nx >= n || ny < 0 || ny >= m) continue;
                if (g[nx][ny] == '#' || dist[nx][ny] != -1) continue;
                dist[nx][ny] = dist[x][y] + 1;
                q.push({nx, ny});
            }
        }
        int ans = 0;
        bool cut = false;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (g[i][j] == 'H') {                      // only houses count
                    if (dist[i][j] == -1) cut = true;      // unreachable house: -1 beats everything
                    else ans = max(ans, dist[i][j]);
                }
        cout << (cut ? -1 : ans) << "\n";
    }
    return 0;
}
