#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> h(n);
    for (auto &x : h) cin >> x;
    vector<int> st;                                   // positions, heights never decrease upwards
    long long best = 0;
    for (int i = 0; i <= n; i++) {
        long long cur = (i < n ? h[i] : 0);           // sentinel of height 0 flushes the stack
        while (!st.empty() && h[st.back()] >= cur) {
            long long height = h[st.back()];
            st.pop_back();
            int left = st.empty() ? -1 : st.back();   // bar before the block that is lower
            best = max(best, height * (i - left - 1));// i = first bar that is not higher
        }
        st.push_back(i);                              // pushing the sentinel is harmless
    }
    cout << best << "\n";
    return 0;
}
