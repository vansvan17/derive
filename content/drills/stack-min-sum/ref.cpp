#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long MOD = 1000000007;
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<long long> a(n);
        for (auto &x : a) cin >> x;
        vector<int> st;                                   // empty again for every test case
        long long ans = 0;
        for (int i = 0; i <= n; i++) {
            long long cur = (i < n ? a[i] : 0);           // sentinel 0 is below every number
            while (!st.empty() && a[st.back()] > cur) {   // strict: i is the first STRICTLY smaller on the right
                int p = st.back();
                st.pop_back();
                int left = st.empty() ? -1 : st.back();   // nearest on the left with a number <= a[p]
                long long cnt = (long long)(p - left) * (i - p);     // places to start * places to end
                ans = (ans + cnt % MOD * (a[p] % MOD)) % MOD;        // reduce BEFORE multiplying
            }
            st.push_back(i);
        }
        cout << ans << "\n";
    }
    return 0;
}
