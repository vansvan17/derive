#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> v(n);
    for (auto &x : v) cin >> x.first >> x.second;
    sort(v.begin(), v.end(), [](const pair<int, int> &x, const pair<int, int> &y) {
        if (x.first != y.first) return x.first > y.first;  // key 1: score, big first
        return x.second < y.second;                        // key 2: penalty, small first; STRICT < (never <=)
    });
    for (auto &x : v) cout << x.first << " " << x.second << "\n";
    return 0;
}
