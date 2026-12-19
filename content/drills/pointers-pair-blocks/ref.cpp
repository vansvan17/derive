#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long S;
    cin >> n >> S;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    sort(a.begin(), a.end());              // the input is not sorted
    long long ans = 0;                     // up to about 2 * 10^10
    int i = 0, j = n - 1;
    while (i < j) {
        long long s = a[i] + a[j];
        if (s < S) {
            i++;
        } else if (s > S) {
            j--;
        } else if (a[i] == a[j]) {         // one block from i to j: choose 2 of m
            long long m = j - i + 1;
            ans += m * (m - 1) / 2;
            break;
        } else {                           // two different blocks
            long long x = a[i], y = a[j], cx = 0, cy = 0;
            while (a[i] == x) { cx++; i++; }   // skip the whole left block
            while (a[j] == y) { cy++; j--; }   // skip the whole right block
            ans += cx * cy;
        }
    }
    cout << ans << "\n";
    return 0;
}
