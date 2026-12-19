#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto &x : a) cin >> x;
    vector<int> idx(n), rnk(n);
    iota(idx.begin(), idx.end(), 0);       // idx = 0, 1, ..., n-1
    sort(idx.begin(), idx.end(), [&](int x, int y) {
        if (a[x] != a[y]) return a[x] < a[y];
        return x < y;                      // equal values: smaller position first, strict
    });
    for (int k = 0; k < n; k++) rnk[idx[k]] = k + 1;  // write into the ORIGINAL position
    for (int i = 0; i < n; i++) cout << rnk[i] << " \n"[i == n - 1];
    return 0;
}
