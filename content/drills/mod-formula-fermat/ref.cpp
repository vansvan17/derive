#include <bits/stdc++.h>
using namespace std;

const long long P = 1000000007;

long long power(long long a, long long b) {
    long long res = 1;
    for (a %= P; b > 0; b >>= 1, a = a * a % P)
        if (b & 1) res = res * a % P;
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    long long inv6 = power(6, P - 2);                // Fermat: the inverse of 6 modulo P
    int t;
    cin >> t;
    while (t--) {
        long long x, y, z, w;
        cin >> x >> y >> z >> w;
        x %= P; y %= P; z %= P; w %= P;              // reduce first: products must fit
        long long diff = (x * y - z * w) % P;        // may be negative here
        diff = (diff + P) % P;                       // now in 0..P-1
        cout << diff * inv6 % P << "\n";
    }
    return 0;
}
