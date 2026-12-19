#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> pre(n + 1, 0);          // pre[0] = 0, long long: up to 5 * 10^13
    for (int i = 1; i <= n; i++) {
        long long w;
        cin >> w;
        pre[i] = pre[i - 1] + w;
    }
    while (q--) {
        long long t;
        cin >> t;
        // first i in 1..n with pre[i] >= t: item t is the last item of crate i if equal
        int i = lower_bound(pre.begin() + 1, pre.end(), t) - pre.begin();
        cout << i << "\n";                    // already 1-based
    }
    return 0;
}
