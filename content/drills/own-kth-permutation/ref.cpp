#include <bits/stdc++.h>
using namespace std;
int main() {
    long long fact[21]; fact[0] = 1;
    for (int i = 1; i <= 20; i++) fact[i] = fact[i - 1] * i;   // 20! fits in long long
    int t; scanf("%d", &t);
    while (t--) {
        int n; long long k; scanf("%d %lld", &n, &k);
        k--;                                                    // k is 1-based, digits need 0-based
        vector<int> unused(n);
        for (int i = 0; i < n; i++) unused[i] = i + 1;
        for (int pos = 0; pos < n; pos++) {
            long long f = fact[n - 1 - pos];
            int idx = k / f; k %= f;
            printf("%d%c", unused[idx], pos + 1 < n ? ' ' : '\n');
            unused.erase(unused.begin() + idx);                 // the list shrinks
        }
    }
}
