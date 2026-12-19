#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        long long n;
        cin >> n;
        vector<long long> small, large;
        for (long long i = 1; i * i <= n; i++) {      // long long: i * i reaches 10^12
            if (n % i != 0) continue;
            small.push_back(i);
            if (i != n / i) large.push_back(n / i);   // the square root is only one divisor
        }
        reverse(large.begin(), large.end());          // large ones were found decreasing
        small.insert(small.end(), large.begin(), large.end());
        cout << small.size() << "\n";
        for (size_t k = 0; k < small.size(); k++) cout << small[k] << (k + 1 < small.size() ? ' ' : '\n');
    }
    return 0;
}
