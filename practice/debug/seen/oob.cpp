#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    long long best = 0;
    for (int i = 0; i < n; i++)
        best = max(best, (long long)a[i] + a[i + 1]);   // bug: i + 1 runs past the end
    cout << best << "\n";
}
