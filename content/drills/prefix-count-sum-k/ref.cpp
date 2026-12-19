#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long K;
    cin >> n >> K;
    map<long long, long long> seen;
    seen[0] = 1;                             // the empty prefix, before the loop
    long long sum = 0, ans = 0;              // ans can reach n * (n + 1) / 2
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        sum += x;
        auto it = seen.find(sum - K);        // ask first (find does not create entries)...
        if (it != seen.end()) ans += it->second;
        seen[sum]++;                         // ...then add the current prefix
    }
    cout << ans << "\n";
    return 0;
}
