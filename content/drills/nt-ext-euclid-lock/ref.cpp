#include <bits/stdc++.h>
using namespace std;

// returns g = gcd(a, b) and sets s, t with a * s + b * t = g
long long ext(long long a, long long b, long long &s, long long &t) {
    if (b == 0) { s = 1; t = 0; return a; }
    long long s1, t1;
    long long g = ext(b, a % b, s1, t1);
    s = t1;                                    // a * t1 + b * (s1 - (a / b) * t1) = g
    t = s1 - (a / b) * t1;
    return g;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int tests;
    cin >> tests;
    while (tests--) {
        long long a, b, c, s, t;
        cin >> a >> b >> c;
        long long g = ext(a, b, s, t);
        if (c % g != 0) { cout << "NO\n"; continue; }      // % of a negative c is 0 or negative, 0 test is safe
        long long m = b / g;                               // the solutions of x repeat every b / g
        long long x = (s * (c / g)) % m;                   // may be negative
        if (x < 0) x += m;                                 // into 0 .. m - 1
        long long y = (c - a * x) / b;                     // exact, may be negative
        cout << x << " " << y << "\n";
    }
    return 0;
}
