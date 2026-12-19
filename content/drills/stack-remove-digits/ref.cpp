#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int k;
        string s;
        cin >> k >> s;
        string st;                                    // new for every ticket
        for (char c : s) {
            while (k > 0 && !st.empty() && st.back() > c) {   // a bigger digit before a smaller one goes
                st.pop_back();
                k--;
            }
            st.push_back(c);
        }
        st.resize(st.size() - k);                     // rubbings left: take them from the end (k >= 0 here)
        size_t p = 0;
        while (p < st.size() && st[p] == '0') p++;    // skip leading zeros
        cout << (p == st.size() ? string("0") : st.substr(p)) << "\n";   // nothing left means 0
    }
    return 0;
}
