#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long L, T;
    cin >> n >> L >> T;
    vector<pair<long long, long long>> ev;     // (coordinate, change of the level)
    ev.push_back({1, 0});                      // sentinels: the sweep covers 1..L completely
    ev.push_back({L + 1, 0});
    for (int i = 0; i < n; i++) {
        long long l, r, v;
        cin >> l >> r >> v;
        ev.push_back({l, v});
        ev.push_back({r + 1, -v});             // first position NOT watered any more
    }
    sort(ev.begin(), ev.end());
    long long level = 0, dry = 0, best = -1, bestCount = 0;
    for (size_t i = 0; i + 1 < ev.size(); i++) {
        level += ev[i].second;
        if (ev[i + 1].first == ev[i].first) continue;   // same coordinate: apply all events first
        long long len = ev[i + 1].first - ev[i].first;  // positions with this level
        if (level < T) dry += len;
        if (level > best) { best = level; bestCount = len; }   // new best: restart the count
        else if (level == best) bestCount += len;
    }
    cout << dry << " " << best << " " << bestCount << "\n";
    return 0;
}
