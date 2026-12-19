#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 1e9 + 7;
using Mat = vector<vector<ll>>;

Mat mul(const Mat &a, const Mat &b) {
    int k = (int)a.size();
    Mat c(k, vector<ll>(k));
    for (int i = 0; i < k; i++)
        for (int j = 0; j < k; j++)
            for (int x = 0; x < k; x++) c[i][j] = (c[i][j] + a[i][x] * b[x][j]) % MOD;
    return c;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int k;
        ll n;
        cin >> k >> n;
        Mat m(k, vector<ll>(k)), r(k, vector<ll>(k));
        vector<ll> f(k);
        for (auto &x : m[0]) cin >> x;
        for (auto &x : f) cin >> x;
        if (n <= k) {
            cout << f[n - 1] << "\n";
            continue;
        }
        for (int i = 1; i < k; i++) m[i][i - 1] = 1;
        for (int i = 0; i < k; i++) r[i][i] = 1;
        for (ll e = n - k; e; e >>= 1) {
            if (e & 1) r = mul(r, m);
            m = mul(m, m);
        }
        ll ans = 0;
        for (int j = 0; j < k; j++) ans = (ans + r[0][j] * f[k - 1 - j]) % MOD;   // newest first
        cout << ans << "\n";
    }
}
