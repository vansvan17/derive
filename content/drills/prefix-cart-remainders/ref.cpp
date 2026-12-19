#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> cnt(m, 0);               // cnt[x]: earlier prefixes with remainder x
    vector<int> first(m, -1);                  // first[x]: earliest index with remainder x, -1 = none
    cnt[0] = 1;                                // the empty prefix, before the loop
    first[0] = 0;
    long long r = 0, ways = 0;                 // ways can reach n(n+1)/2
    int longest = 0;
    for (int i = 1; i <= n; i++) {
        long long p;
        cin >> p;
        r = ((r + p) % m + m) % m;             // C++ % is negative for negative numbers: fix it
        ways += cnt[r];                        // every earlier prefix with this remainder starts a stretch
        if (first[r] != -1) longest = max(longest, i - first[r]);
        cnt[r]++;                              // update only after asking
        if (first[r] == -1) first[r] = i;      // keep the EARLIEST index, never overwrite
    }
    cout << ways << " " << longest << "\n";
    return 0;
}
