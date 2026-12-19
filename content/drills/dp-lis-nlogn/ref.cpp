#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> tails;                       // tails[k] = smallest last value of a length k+1 subsequence
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        auto it = (m == 0)
            ? lower_bound(tails.begin(), tails.end(), x)   // strict: first value >= x gets replaced
            : upper_bound(tails.begin(), tails.end(), x);  // non-decreasing: first value > x gets replaced
        if (it == tails.end()) tails.push_back(x);         // x extends the longest one
        else *it = x;                                      // x makes some length end smaller
    }
    cout << tails.size() << "\n";
    return 0;
}
