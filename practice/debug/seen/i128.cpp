#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// a * b % m without overflow, for m up to about 9e18
ll mulmod(ll a, ll b, ll m) { return (ll)((__int128)a * b % m); }
// print a 128-bit number (cout cannot)
void print128(__int128 x) {
    if (x < 0) { cout << '-'; x = -x; }
    string s; do { s += char('0' + (int)(x % 10)); x /= 10; } while (x > 0);
    reverse(s.begin(), s.end()); cout << s;
}
// does a * b go over lim? (no overflow inside the test)
bool mulOver(ll a, ll b, ll lim) { return a != 0 && b > lim / a; }

int main() {
    ll a = 4000000000000000000LL, m = 9000000000000000001LL;
    cout << mulmod(a, a, m) << "\n";
    print128((__int128)a * a); cout << "\n";
    cout << mulOver(3000000000LL, 4000000000LL, (ll)9e18) << mulOver(3000000000LL, 3000000000LL, (ll)9e18) << "\n";
    ll r; cout << __builtin_mul_overflow(3000000000LL, 4000000000LL, &r) << "\n";
}
