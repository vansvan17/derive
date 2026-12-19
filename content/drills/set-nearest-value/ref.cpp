#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    set<int> s;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        s.insert(x);
    }
    while (m--) {
        int q;
        cin >> q;
        auto it = s.lower_bound(q);        // first stored value >= q, or end()
        if (it == s.end()) cout << "none";             // nothing at or above q: never *it
        else cout << *it;
        cout << " ";
        if (it != s.end() && *it == q) cout << q;      // q itself is stored: it is the answer below too
        else if (it == s.begin()) cout << "none";      // nothing below: never prev(begin())
        else cout << *prev(it);
        cout << "\n";
    }
    return 0;
}
