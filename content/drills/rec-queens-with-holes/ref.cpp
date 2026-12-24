#include <bits/stdc++.h>
using namespace std;

int n;
vector<string> g;
bool col[20], d1[20], d2[20];                  // used column, used diagonal r+c, used diagonal r-c+n-1

// rows 0..r-1 already have a queen; returns the ways to fill rows r..n-1
long long rec(int r) {
    if (r == n) return 1;
    long long ways = 0;
    for (int c = 0; c < n; c++) {
        if (g[r][c] == '#') continue;          // blocked square
        if (col[c] || d1[r + c] || d2[r - c + n - 1]) continue;   // attacked by an earlier queen
        col[c] = d1[r + c] = d2[r - c + n - 1] = true;
        ways += rec(r + 1);
        col[c] = d1[r + c] = d2[r - c + n - 1] = false;           // undo
    }
    return ways;                               // a row with no free square returns 0
}

int main() {
    cin >> n;
    g.resize(n);
    for (auto &s : g) cin >> s;
    cout << rec(0) << "\n";
    return 0;
}
