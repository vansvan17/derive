#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto &x : a) cin >> x;
    vector<int> s = a;                                         // compress to ranks 1..k
    sort(s.begin(), s.end());
    s.erase(unique(s.begin(), s.end()), s.end());
    int k = s.size();
    vector<int> t(k + 1, 0);                                   // Fenwick tree, 1-based
    long long inv = 0;                                         // up to ~2e10
    for (int j = 0; j < n; j++) {
        int r = lower_bound(s.begin(), s.end(), a[j]) - s.begin() + 1;   // rank from 1
        int notBigger = 0;
        for (int i = r; i > 0; i -= i & -i) notBigger += t[i];           // includes equal ones
        inv += j - notBigger;                                  // j numbers came before
        for (int i = r; i <= k; i += i & -i) t[i]++;
    }
    cout << inv << "\n";
    return 0;
}
