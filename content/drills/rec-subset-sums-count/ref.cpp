#include <bits/stdc++.h>
using namespace std;

int n;
long long S;
vector<long long> a;

// the numbers a[0..i-1] are decided; sum is the total of the ones taken.
// returns how many ways to decide a[i..n-1] so that the final total is S
long long rec(int i, long long sum) {
    if (i == n) return sum == S ? 1 : 0;      // all decided: one subset, good or not
    return rec(i + 1, sum)                    // leave a[i]
         + rec(i + 1, sum + a[i]);            // take a[i]
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> S;
    a.resize(n);
    for (auto &x : a) cin >> x;
    cout << rec(0, 0) << "\n";                // the empty subset has sum 0 and is counted when S = 0
    return 0;
}
