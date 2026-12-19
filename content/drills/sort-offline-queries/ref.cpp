#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> a(n), X(q), ans(q);
    for (auto &x : a) cin >> x;
    for (auto &x : X) cin >> x;
    sort(a.begin(), a.end());
    vector<int> ord(q);
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int i, int j) { return X[i] < X[j]; });  // queries by X, keep their index
    int p = 0;
    long long sum = 0;                         // up to 10^5 * 10^9: long long
    for (int k = 0; k < q; k++) {
        int i = ord[k];
        while (p < n && a[p] <= X[i]) sum += a[p++];   // <=, and p never moves back
        ans[i] = sum;                          // write to the ORIGINAL index of the query
    }
    for (int i = 0; i < q; i++) cout << ans[i] << " \n"[i == q - 1];
    return 0;
}
