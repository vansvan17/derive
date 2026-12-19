#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    long long m, b, x, k;
    cin >> m >> b >> x >> k;
    vector<long long> first(m, -1), seq;        // time of first visit, and the walk itself
    while (first[x] == -1) {
        first[x] = seq.size();
        seq.push_back(x);
        x = (x * x + b) % m;                    // x * x needs long long
    }
    long long T = seq.size(), mu = first[x];    // x is the position that repeats
    if (k < T) {
        cout << seq[k] << "\n";                 // still inside the walk we recorded
    } else {
        long long len = T - mu;                 // cycle length
        cout << seq[mu + (k - mu) % len] << "\n";   // subtract mu BEFORE the remainder
    }
    return 0;
}
