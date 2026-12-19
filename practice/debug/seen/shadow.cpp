#include <bits/stdc++.h>
using namespace std;

int n;
int main() {
    int n;                                              // bug: hides the global n
    cin >> n;
    vector<long long> a(n);
    for (int i = 0; i < a.size(); i++) cin >> a[i];
    int total = 0;
    for (long long x : a) total += x;
    if (total = 0) cout << "empty\n";
    cout << total << "\n";
}
