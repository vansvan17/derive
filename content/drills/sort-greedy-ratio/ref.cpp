#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long MOD = 1000000007;
    int T;
    cin >> T;
    while (T--) {
        int n;
        cin >> n;
        vector<long long> t(n), w(n);
        for (int i = 0; i < n; i++) cin >> t[i] >> w[i];
        vector<int> ord(n);
        iota(ord.begin(), ord.end(), 0);
        sort(ord.begin(), ord.end(), [&](int x, int y) {
            long long lhs = t[x] * w[y], rhs = t[y] * w[x];   // up to 10^18: long long, no division
            if (lhs != rhs) return lhs < rhs;                 // x first if t[x]/w[x] < t[y]/w[y]
            return x < y;                                     // equal ratio: smaller index first, strict
        });
        long long clock = 0, total = 0;
        for (int k = 0; k < n; k++) {
            int i = ord[k];
            clock += t[i];                                    // finish time of order i, up to 2*10^14
            total = (total + clock % MOD * w[i]) % MOD;       // reduce the clock BEFORE multiplying by w
            cout << i + 1 << " \n"[k == n - 1];
        }
        cout << total << "\n";
    }
    return 0;
}
