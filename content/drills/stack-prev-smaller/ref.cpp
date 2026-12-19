#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    vector<int> st;                                   // positions, numbers strictly increasing upwards
    for (int i = 0; i < n; i++) {
        while (!st.empty() && a[st.back()] >= a[i]) st.pop_back();   // >= : equal must go too
        cout << (st.empty() ? -1 : a[st.back()]) << (i + 1 < n ? ' ' : '\n');   // answer before the push
        st.push_back(i);
    }
    return 0;
}
