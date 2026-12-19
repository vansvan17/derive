#include <bits/stdc++.h>
using namespace std;

string s;                                          // N as digits
int L, m;
long long memo[20][11][30];                        // only for tight == false; -1 = not computed yet

long long go(int pos, int last, int sum, bool tight) {
    if (pos == L) return (last != 10 && sum == 0) ? 1 : 0;   // started, and digit sum divisible by m
    if (!tight && memo[pos][last][sum] != -1) return memo[pos][last][sum];
    int lim = tight ? s[pos] - '0' : 9;
    long long res = 0;
    for (int d = 0; d <= lim; d++) {
        bool nt = tight && d == lim;
        if (last == 10 && d == 0) res += go(pos + 1, 10, 0, nt);          // still in leading zeros
        else if (d != last) res += go(pos + 1, d, (sum + d) % m, nt);     // real digit, not equal to the previous
    }
    if (!tight) memo[pos][last][sum] = res;
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int Q;
    cin >> Q;
    while (Q--) {
        cin >> s >> m;
        L = s.size();
        memset(memo, -1, sizeof memo);             // new length or new m: forget everything
        cout << go(0, 10, 0, true) << "\n";
    }
    return 0;
}
