#include <bits/stdc++.h>
using namespace std;

vector<int> a, tmp;

// sorts a[l, r) and returns the number of inversions inside it
long long solve(int l, int r) {
    if (r - l < 2) return 0;
    int m = (l + r) / 2;
    long long inv = solve(l, m) + solve(m, r);
    int i = l, j = m, k = l;
    while (i < m || j < r) {
        if (j == r || (i < m && a[i] <= a[j])) {
            tmp[k++] = a[i++];                 // tie: take the LEFT one, equal numbers are no inversion
        } else {
            inv += m - i;                      // a[j] is below all of a[i..m-1]
            tmp[k++] = a[j++];
        }
    }
    copy(tmp.begin() + l, tmp.begin() + r, a.begin() + l);   // the upper level needs this half sorted
    return inv;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    a.resize(n);
    tmp.resize(n);
    for (auto &x : a) cin >> x;
    cout << solve(0, n) << "\n";
    return 0;
}
