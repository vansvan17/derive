#include <bits/stdc++.h>
using namespace std;

long long power(long long a, long long b, long long m) {
    long long res = 1 % m;                 // m = 1: the answer is 0, not 1
    a %= m;                                // reduce first: a can be 10^18
    while (b > 0) {
        if (b & 1) res = res * a % m;      // lowest bit set: use this power of a
        a = a * a % m;                     // base squared, still below m
        b >>= 1;
    }
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        long long a, b, m;
        cin >> a >> b >> m;
        cout << power(a, b, m) << "\n";
    }
    return 0;
}
