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
    long long sum = 0, ans = 0;            // ans can reach about 2 * 10^10
    for (int l = 0, r = 0; r < n; r++) {
        sum += a[r];                       // the new number enters
        while (sum > S) sum -= a[l++];     // shrink until the window fits
        ans += r - l + 1;                  // every start from l to r works; 0 if empty
    }
    cout << ans << "\n";
    return 0;
}
