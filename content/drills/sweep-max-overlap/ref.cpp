#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> ev;                 // (x, type): type 0 = start, 1 = end
    for (int i = 0; i < n; i++) {
        int l, r;
        cin >> l >> r;
        ev.push_back({l, 0});
        ev.push_back({r, 1});                  // closed interval: it still counts at r
    }
    sort(ev.begin(), ev.end());                // same x: start (0) sorts before end (1)
    int cur = 0, best = 0;
    for (auto &e : ev) {
        if (e.second == 0) {
            cur++;
            best = max(best, cur);             // the maximum can only appear right after a start
        } else {
            cur--;
        }
    }
    cout << best << "\n";
    return 0;
}
