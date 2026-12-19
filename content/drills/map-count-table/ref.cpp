#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    map<int, int> cnt;                     // value -> how many copies are in the bag
    while (n--) {
        char op;
        int x;
        cin >> op >> x;
        if (op == '+') {
            cnt[x]++;                      // creates the entry at 0 if it is new
        } else {
            if (--cnt[x] == 0) cnt.erase(x);   // a count of 0 must not stay: size() would count it
        }
        cout << cnt.size() << "\n";        // different values = number of entries
    }
    return 0;
}
