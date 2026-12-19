#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long NEG = LLONG_MIN / 4;           // far from overflow, since we add to it
    int T;
    cin >> T;
    while (T--) {
        int n, k;
        cin >> n >> k;
        // state (j harbour days used, last place); last = 3 means "no day yet"
        vector<array<long long, 4>> cur(k + 1), nxt(k + 1);
        for (auto &row : cur) row.fill(NEG);       // fresh for every plan
        cur[0][3] = 0;
        for (int i = 0; i < n; i++) {
            long long e[3];
            cin >> e[0] >> e[1] >> e[2];
            for (auto &row : nxt) row.fill(NEG);   // refill EVERY day, or old values leak in
            for (int j = 0; j <= k; j++)
                for (int last = 0; last < 4; last++) {
                    if (cur[j][last] == NEG) continue;         // impossible state: never extend it
                    for (int c = 0; c < 3; c++) {
                        if (c == last) continue;               // no same place two days in a row
                        int nj = j + (c == 0);
                        if (nj > k) continue;
                        nxt[nj][c] = max(nxt[nj][c], cur[j][last] + e[c]);
                    }
                }
            swap(cur, nxt);                        // today's table becomes "before the next day"
        }
        long long best = NEG;
        for (int j = 0; j <= k; j++)
            for (int last = 0; last < 3; last++) best = max(best, cur[j][last]);
        cout << best << "\n";
    }
    return 0;
}
