#include <bits/stdc++.h>
using namespace std;

const int M = 1000000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> cnt(M + 1, 0);                        // size M + 1: label M exists
    for (int i = 0; i < n; i++) {
        int v;
        cin >> v;
        cnt[v]++;                                     // a counter: equal labels add up
    }
    vector<int> num(M + 1, 0);
    vector<long long> tot(M + 1, 0);                  // totals reach 2 * 10^11
    for (int d = 1; d <= M; d++)
        for (int m = d; m <= M; m += d) {             // start at d itself, jump by d
            num[d] += cnt[m];
            tot[d] += (long long)cnt[m] * m;          // widen BEFORE multiplying
        }
    while (q--) {
        int d;
        cin >> d;
        cout << num[d] << " " << tot[d] << "\n";
    }
    return 0;
}
