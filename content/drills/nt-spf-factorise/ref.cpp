#include <bits/stdc++.h>
using namespace std;

const int N = 1000000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<int> spf(N + 1, 0);                        // size N + 1: x = N is allowed
    for (int i = 2; i <= N; i++)
        if (spf[i] == 0)                              // still 0: nobody smaller divides i, so i is prime
            for (int j = i; j <= N; j += i)
                if (spf[j] == 0) spf[j] = i;          // keep the FIRST (smallest) prime
    int q;
    cin >> q;
    while (q--) {
        int x;
        cin >> x;
        if (x == 1) { cout << "1\n"; continue; }      // no primes at all, still print something
        bool first = true;
        while (x > 1) {
            int p = spf[x], e = 0;
            while (x % p == 0) { x /= p; e++; }       // divide the whole power of p out
            if (!first) cout << ' ';
            first = false;
            cout << p << '^' << e;
        }
        cout << "\n";
    }
    return 0;
}
