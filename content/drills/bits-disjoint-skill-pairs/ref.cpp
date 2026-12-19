#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    int full = (1 << k) - 1;
    vector<int> a(n, 0);
    vector<long long> f(1 << k, 0);              // f[m] will be: how many hikers have a set inside m
    for (int i = 0; i < n; i++) {
        int c;
        cin >> c;
        while (c--) {
            int x;
            cin >> x;
            a[i] |= 1 << (x - 1);                // item numbers are 1-based, bits are 0-based
        }
        f[a[i]]++;                               // first: exact count of each set
    }
    for (int b = 0; b < k; b++)                  // bit in the OUTER loop: one item at a time
        for (int m = 0; m <= full; m++)
            if ((m >> b) & 1) f[m] += f[m ^ (1 << b)];
    long long ordered = 0, empties = 0;
    for (int i = 0; i < n; i++) {
        ordered += f[full ^ a[i]];               // hikers whose set lies outside a[i]
        if (a[i] == 0) empties++;                // such a hiker is counted as his own partner
    }
    cout << (ordered - empties) / 2 << "\n";     // ordered pairs -> unordered, without i = i
    return 0;
}
