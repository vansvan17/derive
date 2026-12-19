#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int R, C, K;
    cin >> R >> C >> K;
    vector<string> a(R);
    for (auto &row : a) cin >> row;
    const int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};

    auto clear_groups = [&]() {
        bool any = false;
        vector<vector<char>> seen(R, vector<char>(C));
        for (int r = 0; r < R; r++)
            for (int c = 0; c < C; c++) {
                if (a[r][c] == '.' || seen[r][c]) continue;
                char letter = a[r][c];
                vector<pair<int, int>> cells = {{r, c}};
                seen[r][c] = 1;
                for (int i = 0; i < (int)cells.size(); i++) {
                    auto [x, y] = cells[i];
                    for (int k = 0; k < 4; k++) {
                        int nx = x + dx[k], ny = y + dy[k];
                        if (nx < 0 || ny < 0 || nx >= R || ny >= C) continue;
                        if (seen[nx][ny] || a[nx][ny] != letter) continue;
                        seen[nx][ny] = 1;
                        cells.push_back({nx, ny});
                    }
                }
                if ((int)cells.size() < K) continue;
                any = true;
                for (auto [x, y] : cells) a[x][y] = '.';
            }
        return any;
    };
    auto fall = [&]() {
        for (int c = 0; c < C; c++) {
            int w = R - 1;                         // the next free row from below
            for (int r = R - 1; r >= 0; r--)
                if (a[r][c] != '.') {
                    char x = a[r][c];
                    a[r][c] = '.';
                    a[w--][c] = x;
                }
        }
    };

    int rounds = 0;
    while (clear_groups()) {
        rounds++;
        fall();
    }
    cout << rounds << "\n";
    for (auto &row : a) cout << row << "\n";
}
