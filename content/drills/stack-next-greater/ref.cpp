#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    vector<int> ans(n, 0);                  // 0 = no greater number to the right
    vector<int> st;                         // positions still waiting, values never increase upwards
    for (int i = 0; i < n; i++) {
        while (!st.empty() && a[st.back()] < a[i]) {   // strict: equal does not pop
            ans[st.back()] = i + 1;                    // 1-based answer
            st.pop_back();
        }
        st.push_back(i);
    }
    for (int i = 0; i < n; i++) cout << ans[i] << (i + 1 < n ? ' ' : '\n');
    return 0;
}
