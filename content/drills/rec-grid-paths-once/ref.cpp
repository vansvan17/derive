#include <bits/stdc++.h>
using namespace std;

int R, C;
vector<string> g;
bool vis[8][8];
const int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};

// we stand on (r, c), which is already marked; returns paths from here to the bottom-right cell
long long rec(int r, int c) {
    if (r == R - 1 && c == C - 1) return 1;    // arrived: the path ends here (it cannot go on and come back)
    long long ways = 0;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;
        if (g[nr][nc] == '#' || vis[nr][nc]) continue;
        vis[nr][nc] = true;                    // mark on entry
        ways += rec(nr, nc);
        vis[nr][nc] = false;                   // unmark on exit, so other paths may use this cell
    }
    return ways;
}

int main() {
    cin >> R >> C;
    g.resize(R);
    for (auto &s : g) cin >> s;
    if (g[0][0] == '#' || g[R - 1][C - 1] == '#') { cout << 0 << "\n"; return 0; }
    vis[0][0] = true;                          // the start counts as visited
    cout << rec(0, 0) << "\n";                 // 1 x 1 grid: start is the end, one path of one cell
    return 0;
}
