#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> v(n);
    for (auto &x : v) cin >> x.first >> x.second;
    sort(v.begin(), v.end());                  // by l, then by r
    vector<pair<int, int>> res;                // finished blocks
    for (auto &x : v) {
        if (!res.empty() && x.first <= res.back().second)       // touches the last block: <=, not <
            res.back().second = max(res.back().second, x.second);  // max: x may lie inside the block
        else
            res.push_back(x);
    }
    cout << res.size() << "\n";
    for (auto &x : res) cout << x.first << " " << x.second << "\n";
    return 0;
}
