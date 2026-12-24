#include <bits/stdc++.h>
using namespace std;
int main() {
    int t; scanf("%d", &t);
    while (t--) {
        int n; scanf("%d", &n);
        vector<int> a(n);
        for (auto &x : a) scanf("%d", &x);
        int i = n - 2;
        while (i >= 0 && a[i] <= a[i + 1]) i--;      // strict: a[i] > a[i+1] stops
        if (i < 0) { puts("-1"); continue; }          // whole array is non-decreasing
        int j = n - 1;
        while (a[j] >= a[i]) j--;                     // last value strictly smaller than a[i]
        swap(a[i], a[j]);
        for (int l = i + 1, r = n - 1; l < r; l++, r--) swap(a[l], a[r]);  // reverse tail
        for (int k = 0; k < n; k++) printf("%d%c", a[k], k + 1 < n ? ' ' : '\n');
    }
}
