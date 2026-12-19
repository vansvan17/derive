#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    multiset<int> ms;
    while (q--) {
        string op;
        cin >> op;
        if (op == "add") {
            int x;
            cin >> x;
            ms.insert(x);
        } else if (op == "del") {
            int x;
            cin >> x;
            auto it = ms.find(x);          // ms.erase(x) would remove ALL copies of x
            if (it != ms.end()) ms.erase(it);   // erase(end()) is a crash, so check first
        } else {
            if (ms.empty()) cout << "empty\n";  // begin() of an empty set is not a value
            else cout << *ms.begin() << " " << *ms.rbegin() << "\n";   // smallest, largest
        }
    }
    return 0;
}
