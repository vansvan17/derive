#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q, inside = 0;
    cin >> q;
    vector<array<int, 2>> ch(1, {0, 0});           // node 0 is the root, child 0 means "none"
    vector<int> cnt(1);
    auto change = [&](int x, int d) {
        int u = 0;
        for (int b = 29; b >= 0; b--) {
            int c = x >> b & 1;
            if (!ch[u][c]) {
                ch[u][c] = (int)ch.size();         // set the link before the vector grows
                ch.push_back({0, 0});
                cnt.push_back(0);
            }
            u = ch[u][c];
            cnt[u] += d;
        }
        inside += d;
    };
    while (q--) {
        char c;
        int x;
        cin >> c >> x;
        if (c == '+') change(x, 1);
        else if (c == '-') change(x, -1);
        else if (!inside) cout << -1 << "\n";
        else {
            int u = 0, best = 0;
            for (int b = 29; b >= 0; b--) {
                int want = !(x >> b & 1), v = ch[u][want];
                if (v && cnt[v] > 0) best |= 1 << b, u = v;
                else u = ch[u][!want];
            }
            cout << best << "\n";
        }
    }
}
