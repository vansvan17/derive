#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> lv(n + 1), su(n + 1, 0);
    vector<int> cu(n + 1, 0), cd(n + 1, 0);        // index 0 stays 0: the empty prefix
    for (int i = 1; i <= n; i++) cin >> lv[i];
    for (int i = 1; i <= n; i++) {
        cu[i] = cu[i - 1];
        cd[i] = cd[i - 1];
        su[i] = su[i - 1];
        if (i >= 2 && lv[i] > lv[i - 1]) {         // day 1 has no day before it
            cu[i]++;
            su[i] += lv[i];                        // sums reach 2 * 10^14
        }
        if (i >= 2 && lv[i] < lv[i - 1]) cd[i]++;  // equal levels are neither
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        // days l+1..r count: the flag of day l looks at day l-1, outside the period
        cout << cu[r] - cu[l] << " " << cd[r] - cd[l] << " " << su[r] - su[l] << "\n";
    }
    return 0;
}
