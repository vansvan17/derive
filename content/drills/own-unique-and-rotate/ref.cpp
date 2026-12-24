#include <bits/stdc++.h>
using namespace std;
vector<int> a;
void rev(int l, int r) {                    // reverses the half-open range [l, r)
    for (r--; l < r; l++, r--) swap(a[l], a[r]);
}
int main() {
    int n; long long r; scanf("%d %lld", &n, &r);
    a.resize(n);
    for (auto &x : a) scanf("%d", &x);
    int m = 0;                              // write pointer: a[0..m) is the result so far
    for (int i = 0; i < n; i++)
        if (m == 0 || a[i] != a[m - 1]) a[m++] = a[i];
    int s = r % m;                          // r may exceed m (m >= 1 always)
    rev(0, s); rev(s, m); rev(0, m);        // three reversals = rotate left by s
    printf("%d\n", m);
    for (int i = 0; i < m; i++) printf("%d%c", a[i], i + 1 < m ? ' ' : '\n');
}
