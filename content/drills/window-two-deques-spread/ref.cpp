#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, w;
        cin >> n >> w;
        vector<long long> a(n);
        for (auto &x : a) cin >> x;
        deque<int> mx, mn;                 // declared per test case: they start empty
        long long total = 0;               // also per test case
        for (int r = 0; r < n; r++) {
            while (!mx.empty() && a[mx.back()] <= a[r]) mx.pop_back();   // readings fall front to back
            mx.push_back(r);
            while (!mn.empty() && a[mn.back()] >= a[r]) mn.pop_back();   // readings rise front to back
            mn.push_back(r);
            if (mx.front() <= r - w) mx.pop_front();   // front place left the window
            if (mn.front() <= r - w) mn.pop_front();   // do it for BOTH lists
            if (r >= w - 1) total += a[mx.front()] - a[mn.front()];
        }
        cout << total << "\n";
    }
    return 0;
}
