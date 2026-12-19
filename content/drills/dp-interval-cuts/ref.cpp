#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        long long L;
        int n;
        cin >> L >> n;
        vector<long long> x(n + 2);
        x[0] = 0;
        for (int i = 1; i <= n; i++) cin >> x[i];
        x[n + 1] = L;
        sort(x.begin(), x.end());                  // marks arrive in any order
        int N = n + 2;
        vector<vector<long long>> f(N, vector<long long>(N, 0));   // f[i][i+1] = 0 stays
        for (int len = 2; len < N; len++)          // shorter intervals first
            for (int i = 0; i + len < N; i++) {
                int j = i + len;
                long long best = LLONG_MAX;
                for (int k = i + 1; k < j; k++)    // first cut at mark k
                    best = min(best, f[i][k] + f[k][j]);
                f[i][j] = best + (x[j] - x[i]);    // the cut costs the piece length (positions, not indices)
            }
        cout << f[0][N - 1] << "\n";
    }
    return 0;
}
