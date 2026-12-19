#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    long long s;
    cin >> n >> m >> s;
    vector<vector<long long>> g(n, vector<long long>(m));
    int top = 0, bottom = n - 1, left = 0, right = m - 1;
    long long v = s;
    while (top <= bottom && left <= right) {
        for (int j = left; j <= right; j++) g[top][j] = v++;
        top++;
        for (int i = top; i <= bottom; i++) g[i][right] = v++;
        right--;
        if (top <= bottom) {                              // else the top row was the last row
            for (int j = right; j >= left; j--) g[bottom][j] = v++;
            bottom--;
        }
        if (left <= right) {                              // else the right column was the last column
            for (int i = bottom; i >= top; i--) g[i][left] = v++;
            left++;
        }
    }
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) cout << g[i][j] << (j + 1 < m ? ' ' : '\n');
    bool firstOut = true;
    for (int d = 0; d <= n + m - 2; d++)
        for (int i = min(d, n - 1); i >= max(0, d - m + 1); i--) {   // bottom-left end up to top-right end
            if (!firstOut) cout << ' ';
            firstOut = false;
            cout << g[i][d - i];
        }
    cout << "\n";
    return 0;
}
