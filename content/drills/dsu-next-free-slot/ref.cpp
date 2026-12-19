#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<int> nxt(n + 2);
    iota(nxt.begin(), nxt.end(), 0);                  // nxt[n+1] = n+1 is the sentinel, never joined
    auto find = [&](int x) {
        int r = x;
        while (nxt[r] != r) r = nxt[r];               // first free bay (or n+1)
        while (nxt[x] != r) { int y = nxt[x]; nxt[x] = r; x = y; }   // flatten
        return r;
    };
    while (k--) {
        int b;
        cin >> b;
        nxt[b] = b + 1;                               // closed bay: join to the right
    }
    while (m--) {
        int p;
        cin >> p;
        int x = find(p);
        if (x == n + 1) cout << 0;
        else { cout << x; nxt[x] = x + 1; }           // join the FOUND bay x, not p
        cout << (m ? ' ' : '\n');
    }
    return 0;
}
