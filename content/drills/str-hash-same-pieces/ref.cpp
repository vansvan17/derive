#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const ull M = 1000000007ULL, B = 131;
    int n, q;
    string s;
    cin >> n >> q >> s;
    vector<ull> h(n + 1, 0), pw(n + 1, 1);       // h[i] = hash of the first i letters
    for (int i = 0; i < n; i++) {
        h[i + 1] = (h[i] * B + (s[i] - 'a' + 1)) % M;   // product < 1.1*10^12, fits easily
        pw[i + 1] = pw[i] * B % M;                      // reduce the powers too
    }
    auto get = [&](int start, int len) {                // hash of s[start .. start+len-1], start 0-based
        return (h[start + len] + M - h[start] * pw[len] % M) % M;   // + M: never go below zero
    };
    while (q--) {
        int x, y, len;
        cin >> x >> y >> len;                            // x and y are 1-based
        cout << (get(x - 1, len) == get(y - 1, len) ? "YES" : "NO") << "\n";
    }
    return 0;
}
