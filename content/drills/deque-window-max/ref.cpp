#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    deque<int> dq;                                    // positions, numbers decrease front to back
    for (int i = 0; i < n; i++) {
        while (!dq.empty() && a[dq.back()] <= a[i]) dq.pop_back();   // older and not bigger: useless
        dq.push_back(i);
        if (dq.front() <= i - k) dq.pop_front();      // left the window (position i-k is outside)
        if (i >= k - 1) cout << a[dq.front()] << (i + 1 < n ? ' ' : '\n');   // window is complete
    }
    return 0;
}
