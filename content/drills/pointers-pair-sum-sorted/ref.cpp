#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long S;
    cin >> n >> S;
    vector<long long> a(n);                // long long: a[i] + a[j] passes int
    for (auto &x : a) cin >> x;
    long long ans = 0;                     // up to about 2 * 10^10
    int i = 0, j = n - 1;
    while (i < j) {
        if (a[i] + a[j] <= S) {
            ans += j - i;                  // a[i] fits with every place i+1 .. j
            i++;
        } else {
            j--;                           // a[j] is too big for this i and all later i
        }
    }
    cout << ans << "\n";
    return 0;
}
