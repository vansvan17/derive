#include <bits/stdc++.h>
using namespace std;
int n;
vector<int> a;
// first index in [0, n] whose value is >= x (n if none); half-open [lo, hi)
int firstGE(int x) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (a[mid] >= x) hi = mid; else lo = mid + 1;
    }
    return lo;
}
// first index in [0, n] whose value is > x (n if none)
int firstGT(int x) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (a[mid] > x) hi = mid; else lo = mid + 1;
    }
    return lo;
}
int main() {
    scanf("%d", &n);
    a.resize(n);
    for (auto &x : a) scanf("%d", &x);
    int q; scanf("%d", &q);
    while (q--) {
        int x; scanf("%d", &x);
        int l = firstGE(x), u = firstGT(x);
        printf("%d %d\n", l + 1, u - l);   // 1-based position; n+1 when none
    }
}
