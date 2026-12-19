#include <bits/stdc++.h>
using namespace std;

static int cnt[1000001];                    // global: zero at the start

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<int> a(n);
        int ans = 0;
        for (auto &x : a) {
            cin >> x;
            if (++cnt[x] == 2) ans++;       // exactly 2: counted once, never again
        }
        cout << ans << "\n";
        for (int x : a) cnt[x] = 0;         // clean ONLY what this test touched
    }
    return 0;
}
