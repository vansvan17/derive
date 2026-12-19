#include <bits/stdc++.h>
using namespace std;

long long gcd2(long long a, long long b) { return b == 0 ? a : gcd2(b, a % b); }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long C;
    cin >> n >> C;
    long long g = 0, l = 1;
    bool big = false;
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        g = gcd2(g, x);                         // gcd(0, x) = x
        if (big) continue;                      // lcm already too large, only the gcd goes on
        long long k = x / gcd2(l, x);           // new lcm = l * k
        if (l > C / k) big = true;              // l * k > C, tested without multiplying
        else l *= k;                            // safe now: l * k <= C
    }
    cout << g << " ";
    if (big) cout << "BIG\n"; else cout << l << "\n";
    return 0;
}
