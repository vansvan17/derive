#include <bits/stdc++.h>
using namespace std;
vector<pair<int,int>> a, tmp;
// sorts the half-open range [l, r) by .first only, keeping input order on ties
void msort(int l, int r) {
    if (r - l <= 1) return;
    int m = (l + r) / 2;
    msort(l, m); msort(m, r);
    int i = l, j = m, k = l;
    while (i < m && j < r) {
        if (a[j].first < a[i].first) tmp[k++] = a[j++];   // right only if STRICTLY smaller
        else tmp[k++] = a[i++];                            // tie: take the left one
    }
    while (i < m) tmp[k++] = a[i++];
    while (j < r) tmp[k++] = a[j++];
    for (int x = l; x < r; x++) a[x] = tmp[x];             // copy back
}
int main() {
    int n; scanf("%d", &n);
    a.resize(n); tmp.resize(n);
    for (auto &p : a) scanf("%d %d", &p.first, &p.second);
    msort(0, n);
    for (auto &p : a) printf("%d %d\n", p.first, p.second);
}
