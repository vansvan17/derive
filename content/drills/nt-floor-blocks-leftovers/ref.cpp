#include <bits/stdc++.h>
using namespace std;

const long long P = 1000000007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        long long n;
        cin >> n;
        long long sub = 0;                               // sum of i * floor(n / i), modulo P
        for (long long l = 1, r; l <= n; l = r + 1) {
            long long q = n / l;
            r = n / q;                                   // last i with the same quotient q
            long long a = l + r, b = r - l + 1;          // block sum of i is a * b / 2
            if (a % 2 == 0) a /= 2; else b /= 2;         // exactly one is even: halve it BEFORE reducing
            long long block = (a % P) * (b % P) % P;     // both factors below P, product fits
            sub = (sub + (q % P) * block) % P;
        }
        long long nn = n % P;
        long long ans = ((nn * nn - sub) % P + P) % P;   // n*n - sub, may be negative
        cout << ans << "\n";
    }
    return 0;
}
