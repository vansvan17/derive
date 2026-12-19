#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> t(n + 1, 0);                 // 1-based, t[0] is never used
    while (q--) {
        int type, i;
        cin >> type >> i;
        if (type == 1) {
            long long v;
            cin >> v;
            for (; i <= n; i += i & -i) t[i] += v;     // climb up: i <= n, not i < n
        } else {
            long long s = 0;
            for (; i > 0; i -= i & -i) s += t[i];      // climb down: stop at 0
            cout << s << "\n";
        }
    }
    return 0;
}
