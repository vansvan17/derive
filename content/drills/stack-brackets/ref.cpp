#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        vector<char> st;                          // new for every string
        bool ok = true;
        for (char c : s) {
            if (c == '(' || c == '[' || c == '{') {
                st.push_back(c);
            } else {
                if (st.empty()) { ok = false; break; }      // nothing to close
                char o = st.back();
                st.pop_back();
                if ((c == ')' && o != '(') || (c == ']' && o != '[') || (c == '}' && o != '{')) {
                    ok = false;                              // wrong kind
                    break;
                }
            }
        }
        if (!st.empty()) ok = false;              // opened but never closed
        cout << (ok ? "YES" : "NO") << "\n";
    }
    return 0;
}
