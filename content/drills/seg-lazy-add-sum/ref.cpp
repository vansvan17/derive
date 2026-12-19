#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n, q;
vector<ll> a, sm, lz;                                    // sm = node sums, lz = pending adds
void app(int k, int lo, int hi, ll v) { sm[k] += v * (hi - lo + 1); lz[k] += v; }   // length factor; += not =
void push(int k, int lo, int hi) {
    if (lz[k] == 0) return;
    int mid = (lo + hi) / 2;
    app(2 * k, lo, mid, lz[k]); app(2 * k + 1, mid + 1, hi, lz[k]); lz[k] = 0;
}
void build(int k, int lo, int hi) {
    if (lo == hi) { sm[k] = a[lo]; return; }
    int mid = (lo + hi) / 2;
    build(2 * k, lo, mid); build(2 * k + 1, mid + 1, hi);
    sm[k] = sm[2 * k] + sm[2 * k + 1];
}
void update(int k, int lo, int hi, int l, int r, ll v) {   // closed ranges everywhere
    if (r < lo || hi < l) return;
    if (l <= lo && hi <= r) { app(k, lo, hi, v); return; }
    push(k, lo, hi);                                       // push BEFORE going down
    int mid = (lo + hi) / 2;
    update(2 * k, lo, mid, l, r, v); update(2 * k + 1, mid + 1, hi, l, r, v);
    sm[k] = sm[2 * k] + sm[2 * k + 1];                     // recompute from the children
}
ll query(int k, int lo, int hi, int l, int r) {
    if (r < lo || hi < l) return 0;
    if (l <= lo && hi <= r) return sm[k];
    push(k, lo, hi);                                       // the query must push too
    int mid = (lo + hi) / 2;
    return query(2 * k, lo, mid, l, r) + query(2 * k + 1, mid + 1, hi, l, r);
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> q;
    a.assign(n + 1, 0); sm.assign(4 * n, 0); lz.assign(4 * n, 0);
    for (int i = 1; i <= n; i++) cin >> a[i];
    build(1, 1, n);
    while (q--) {
        int t, l, r;
        cin >> t >> l >> r;
        if (t == 1) { ll v; cin >> v; update(1, 1, n, l, r, v); }
        else cout << query(1, 1, n, l, r) << "\n";
    }
    return 0;
}
