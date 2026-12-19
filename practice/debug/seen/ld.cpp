#include <bits/stdc++.h>
using namespace std;

int main() {
    // how many binary digits each type keeps exactly
    cout << "double keeps " << numeric_limits<double>::digits << " bits, long double keeps "
         << numeric_limits<long double>::digits << " bits, sizeof(long double) = " << sizeof(long double) << "\n";

    // 1. whole numbers: the first one a type cannot hold
    long long big = (1LL << 53) + 1;                    // 9007199254740993
    cout << big << " as double      = " << fixed << setprecision(0) << (double)big << "\n";
    cout << big << " as long double = " << (long double)big << "\n";

    // 2. square root of a number near 1e18
    long long r = 999999999, x = r * r + 2 * r;         // x = (r+1)^2 - 1, so the true floor square root is r
    cout << "true floor sqrt " << r << ", (long long)sqrt(x) = " << (long long)sqrt((double)x)
         << ", (long long)sqrtl(x) = " << (long long)sqrtl((long double)x) << "\n";

    // 3. the fix that is right with any type: take the float answer, then step to the exact one
    long long s = (long long)sqrtl((long double)x);
    while (s * s > x) s--;
    while ((s + 1) * (s + 1) <= x) s++;
    cout << "after the fix-up loop: " << s << "\n";

    // 4. pow() returns a float: do not use it for whole numbers
    long long p = 1; for (int i = 0; i < 17; i++) p *= 10;
    cout << "10^17 + 1 by a loop = " << p + 1 << ", by pow = " << (long long)(pow(10, 17) + 1) << "\n";

    // 5. sums of many small fractions drift
    double sd = 0; long double sl = 0;
    for (int i = 0; i < 10000000; i++) { sd += 0.1; sl += 0.1L; }
    cout << setprecision(10) << "0.1 added 10^7 times: double " << sd << ", long double " << sl << "\n";

    // 6. never compare floats with ==
    double a = 0.1 + 0.2;
    cout << "0.1 + 0.2 == 0.3 is " << (a == 0.3 ? "true" : "false") << ", with eps it is "
         << (fabs(a - 0.3) < 1e-9 ? "true" : "false") << "\n";
}
