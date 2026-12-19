#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<array<int, 3>> e(m);
    for (auto &[w, u, v] : e) cin >> u >> v >> w;  // w first, so that sort uses it
    sort(e.begin(), e.end());
    vector<int> p(n + 1);
    iota(p.begin(), p.end(), 0);
    auto find = [&](int x) {
        while (p[x] != x) x = p[x] = p[p[x]];
        return x;
    };
    ll total = 0;
    int taken = 0;
    for (auto [w, u, v] : e) {
        int a = find(u), b = find(v);
        if (a == b) continue;
        p[a] = b;
        total += w;
        taken++;
    }
    cout << (taken == n - 1 ? total : -1) << "\n";
}
