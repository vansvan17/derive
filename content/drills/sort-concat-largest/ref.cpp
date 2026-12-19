#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        cin >> n;
        vector<string> s(n);
        for (auto &x : s) cin >> x;                // read pieces as text: they may be very long, with leading zeros
        sort(s.begin(), s.end(), [](const string &x, const string &y) {
            return x + y > y + x;                  // x first if "xy" is bigger; strict, equal gluings give false
        });
        string big;
        for (auto &x : s) big += x;
        sort(s.begin(), s.end(), [](const string &x, const string &y) {
            return x + y < y + x;                  // the same rule turned round
        });
        string small;
        for (auto &x : s) small += x;
        cout << big << "\n" << small << "\n";
    }
    return 0;
}
