#include <bits/stdc++.h>
using namespace std;
int main() {
    mt19937 rng(712367);
    int t; scanf("%d", &t);
    while (t--) {
        int n, k; scanf("%d %d", &n, &k);
        vector<int> a(n);
        for (auto &x : a) scanf("%d", &x);
        int target = k - 1;                     // k is 1-based, indices are 0-based
        int lo = 0, hi = n;                     // answer index lies in [lo, hi)
        while (true) {
            int p = a[lo + rng() % (hi - lo)];  // random pivot value
            int lt = lo, i = lo, gt = hi;       // [lo,lt) < p, [lt,i) == p, [gt,hi) > p
            while (i < gt) {
                if (a[i] < p) swap(a[i++], a[lt++]);
                else if (a[i] > p) swap(a[i], a[--gt]);
                else i++;
            }
            if (target < lt) hi = lt;
            else if (target >= gt) lo = gt;
            else { printf("%d\n", p); break; }  // target falls in the equal block
        }
    }
}
