#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> A(n), B(m);          // long long: a gap can be 2 * 10^9
    for (auto &x : A) cin >> x;
    for (auto &x : B) cin >> x;
    long long best = LLONG_MAX;
    int i = 0, j = 0;
    while (i < n && j < m) {               // && : stop when either list ends
        best = min(best, llabs(A[i] - B[j]));   // compare the pair first
        if (A[i] < B[j]) i++;              // the smaller one has no better partner
        else j++;
    }
    cout << best << "\n";
    return 0;
}
