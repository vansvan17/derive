#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto &x : a) cin >> x;
    vector<int> v = a;
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(), v.end()), v.end());   // unique only moves: the erase cuts the tail off
    cout << v.size() << "\n";
    for (int i = 0; i < n; i++) {
        // position in the sorted distinct list, +1 because ranks start at 1
        cout << lower_bound(v.begin(), v.end(), a[i]) - v.begin() + 1 << (i + 1 < n ? " " : "\n");
    }
    return 0;
}
