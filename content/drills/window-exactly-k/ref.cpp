#include <bits/stdc++.h>
using namespace std;

// number of non-empty stretches whose sum is at most K
long long atMost(const vector<long long> &a, long long K) {
    if (K < 0) return 0;                   // nothing has a negative sum: no loop at all
    long long sum = 0, cnt = 0;
    for (int l = 0, r = 0; r < (int)a.size(); r++) {
        sum += a[r];                       // new number enters
        while (sum > K) sum -= a[l++];     // shrink until it fits (l can reach r + 1)
        cnt += r - l + 1;                  // starts l..r all work
    }
    return cnt;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        long long K;
        cin >> n >> K;
        vector<long long> a(n);
        for (auto &x : a) cin >> x;
        cout << atMost(a, K) - atMost(a, K - 1) << "\n";   // exactly K
    }
    return 0;
}
