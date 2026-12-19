#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        priority_queue<long long> lo;                                      // lower half, biggest on top
        priority_queue<long long, vector<long long>, greater<>> hi;        // upper half, smallest on top
        long long sum = 0;                 // up to 2e5 numbers of 1e9: long long
        string line;
        for (int i = 0; i < n; i++) {
            long long x;
            cin >> x;
            lo.push(x);                    // x goes through lo, then its biggest moves to hi:
            hi.push(lo.top());             // so every number in lo stays <= every number in hi
            lo.pop();
            if (hi.size() > lo.size()) {   // keep lo equal to hi or one bigger
                lo.push(hi.top());
                hi.pop();
            }
            long long med = lo.top();      // lower median: top of lo, for odd and even count
            sum += med;
            line += to_string(med) + (i + 1 < n ? " " : "");
        }
        cout << line << "\n" << sum << "\n";
    }
    return 0;
}
