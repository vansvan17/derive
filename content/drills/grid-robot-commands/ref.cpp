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
        int x = 0, y = 0;
        for (int i = 0; i < n; i++) {
            cin >> g[i];
            for (int j = 0; j < m; j++)
                if (g[i][j] == 'S') { x = i; y = j; }
        }
        string cmd;
        cin >> cmd;
        vector<char> seen(n * m, 0);            // fresh for every test case
        seen[x * m + y] = 1;                    // the start cell counts
        int cells = 1;
        for (char c : cmd) {
            int nx = x, ny = y;
            if (c == 'U') nx = (x - 1 + n) % n;     // + n: a negative remainder would be negative
            if (c == 'D') nx = (x + 1) % n;
            if (c == 'L') ny = (y - 1 + m) % m;
            if (c == 'R') ny = (y + 1) % m;
            if (g[nx][ny] == '#') continue;         // refused: nothing changes
            x = nx;
            y = ny;
            if (!seen[x * m + y]) { seen[x * m + y] = 1; cells++; }   // count the cell BEFORE the dock check
            if (g[x][y] == '!') break;              // docked: ignore the rest
        }
        cout << x + 1 << " " << y + 1 << " " << cells << "\n";        // 1-based
    }
    return 0;
}
