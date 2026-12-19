#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        cin >> n;
        vector<long long> g(n), b(n);
        for (auto &x : g) cin >> x;
        for (auto &x : b) cin >> x;
        vector<int> og(n), ob(n);
        iota(og.begin(), og.end(), 0);
        iota(ob.begin(), ob.end(), 0);
        sort(og.begin(), og.end(), [&](int x, int y) { return g[x] != g[y] ? g[x] > g[y] : x < y; });  // big groups first
        sort(ob.begin(), ob.end(), [&](int x, int y) { return b[x] != b[y] ? b[x] > b[y] : x < y; });  // big rooms first
        vector<int> room(n);                   // room[i] = room given to group i, indexed by INPUT position
        long long empty = 0;
        bool ok = true;
        for (int k = 0; k < n; k++) {
            int gi = og[k], rj = ob[k];        // k-th biggest group with k-th biggest room
            if (b[rj] < g[gi]) ok = false;
            empty += b[rj] - g[gi];            // up to 10^5 * 10^9: long long
            room[gi] = rj + 1;                 // write at the group's own position, rooms are 1-based
        }
        if (!ok) {
            cout << "NO\n";
            continue;
        }
        cout << "YES " << empty << "\n";
        for (int i = 0; i < n; i++) cout << room[i] << " \n"[i == n - 1];
    }
    return 0;
}
