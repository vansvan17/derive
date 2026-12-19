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
    long long sum = 0;
    int best = 0;
    for (int l = 0, r = 0; r < n; r++) {
        sum += a[r];                       // the new number enters
        while (sum > S) sum -= a[l++];     // numbers leave from the left until it fits
        best = max(best, r - l + 1);       // longest good stretch ending at r
    }
    cout << best << "\n";
    return 0;
}
