#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> a(n + 1);
    for (int i = 1; i <= n; i++) cin >> a[i];
    vector<int> L(q), R(q);
    vector<ll> X(q);
    for (int j = 0; j < q; j++) cin >> L[j] >> R[j] >> X[j];
    vector<int> day(n), ord(q);
    iota(day.begin(), day.end(), 1);                       // day numbers 1..n
    iota(ord.begin(), ord.end(), 0);                       // question numbers 0..q-1
    sort(day.begin(), day.end(), [&](int u, int v) { return a[u] < a[v]; });
    sort(ord.begin(), ord.end(), [&](int u, int v) { return X[u] < X[v]; });
    vector<int> cnt(n + 1, 0);                             // Fenwick trees, 1-based
    vector<ll> tot(n + 1, 0);
    auto add = [&](int i, ll v) { for (int d = i; d <= n; d += d & -d) { cnt[d]++; tot[d] += v; } };
    auto pre = [&](int i) { int c = 0; ll s = 0; for (; i > 0; i -= i & -i) { c += cnt[i]; s += tot[i]; } return make_pair(c, s); };
    vector<pair<int, ll>> ans(q);
    int p = 0;
    for (int j : ord) {                                    // questions by increasing x
        while (p < n && a[day[p]] <= X[j]) { add(day[p], a[day[p]]); p++; }   // <=, never goes back
        auto hi = pre(R[j]), lo = pre(L[j] - 1);           // l - 1, not l
        ans[j] = {hi.first - lo.first, hi.second - lo.second};   // original index j
    }
    for (int j = 0; j < q; j++) cout << ans[j].first << " " << ans[j].second << "\n";
    return 0;
}
