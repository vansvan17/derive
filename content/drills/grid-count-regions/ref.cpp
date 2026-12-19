#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (auto &row : g) cin >> row;
    const int dx[4] = {-1, 1, 0, 0};
    const int dy[4] = {0, 0, -1, 1};
    int islands = 0;
    vector<pair<int, int>> st;                      // explicit stack, no recursion
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            if (g[i][j] != '#') continue;
            islands++;                              // a new, unvisited island
            g[i][j] = '.';                          // mark when PUSHING
            st.push_back({i, j});
            while (!st.empty()) {
                auto [x, y] = st.back();
                st.pop_back();
                for (int d = 0; d < 4; d++) {
                    int nx = x + dx[d], ny = y + dy[d];
                    if (nx < 0 || nx >= n || ny < 0 || ny >= m) continue;   // rows vs n, columns vs m
                    if (g[nx][ny] != '#') continue;
                    g[nx][ny] = '.';
                    st.push_back({nx, ny});
                }
            }
        }
    cout << islands << "\n";
    return 0;
}
