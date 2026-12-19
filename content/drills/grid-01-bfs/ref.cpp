#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int R, C;
    cin >> R >> C;
    vector<string> a(R);
    for (auto &row : a) cin >> row;
    vector<vector<int>> dist(R, vector<int>(C, INT_MAX));
    deque<pair<int, int>> dq;
    dist[0][0] = a[0][0] == '#';
    dq.push_back({0, 0});
    const int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
    while (!dq.empty()) {
        auto [x, y] = dq.front();
        dq.pop_front();
        for (int k = 0; k < 4; k++) {
            int nx = x + dx[k], ny = y + dy[k];
            if (nx < 0 || ny < 0 || nx >= R || ny >= C) continue;
            int w = a[nx][ny] == '#', nd = dist[x][y] + w;
            if (nd < dist[nx][ny]) {
                dist[nx][ny] = nd;
                if (w) dq.push_back({nx, ny});
                else dq.push_front({nx, ny});      // same distance: goes first
            }
        }
    }
    cout << dist[R - 1][C - 1] << "\n";
}
