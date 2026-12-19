#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, m, k;
        cin >> n >> m >> k;
        vector<long long> a(n), b(m);
        for (auto &x : a) cin >> x;
        for (auto &x : b) cin >> x;
        sort(a.begin(), a.end());          // both lists must be sorted for the idea to hold
        sort(b.begin(), b.end());
        // (sum, i, j) with the smallest sum on top; sums reach 4e9: long long
        priority_queue<tuple<long long, int, int>, vector<tuple<long long, int, int>>, greater<>> pq;
        for (int i = 0; i < n && i < k; i++) pq.push({a[i] + b[0], i, 0});   // first main for each starter
        string line;
        for (int got = 0; got < k && !pq.empty(); got++) {      // stops early if all n*m are used
            auto [s, i, j] = pq.top();
            pq.pop();
            line += (got ? " " : "") + to_string(s);
            if (j + 1 < m) pq.push({a[i] + b[j + 1], i, j + 1}); // only the next main for this starter
        }
        cout << line << "\n";
    }
    return 0;
}
