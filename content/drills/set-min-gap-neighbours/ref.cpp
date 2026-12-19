#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int q;
        cin >> q;
        set<long long> pos;                // cars now parked
        multiset<long long> gaps;          // distance between each pair of neighbouring cars
        while (q--) {
            char op;
            long long x;
            cin >> op >> x;
            if (op == '+') pos.insert(x);
            auto it = pos.find(x);         // x is in pos now (just added, or about to leave)
            bool hasL = it != pos.begin(), hasR = next(it) != pos.end();
            long long l = hasL ? *prev(it) : 0, r = hasR ? *next(it) : 0;
            if (op == '+') {
                if (hasL && hasR) gaps.erase(gaps.find(r - l));    // the old gap is cut in two
                if (hasL) gaps.insert(x - l);
                if (hasR) gaps.insert(r - x);
            } else {
                if (hasL) gaps.erase(gaps.find(x - l));            // find + erase(iterator): ONE copy only
                if (hasR) gaps.erase(gaps.find(r - x));
                if (hasL && hasR) gaps.insert(r - l);              // the two sides become one gap
                pos.erase(it);
            }
            cout << (gaps.empty() ? -1 : *gaps.begin()) << "\n";
        }
    }
    return 0;
}
