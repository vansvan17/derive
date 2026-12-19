// t tests. Each test: n numbers between 1 and 100. Print how many different numbers it has.
// Try:  echo "2  3 1 2 2  2 1 5" | ./a      (the right output is 2 then 2)
#include <bits/stdc++.h>
using namespace std;

int seen[101];

int main() {
    int t;
    cin >> t;
    while (t--) {
        int n, different = 0;
        cin >> n;
        for (int i = 0; i < n; i++) {
            int x;
            cin >> x;
            if (!seen[x]) { seen[x] = 1; different++; }
        }
        cout << different << "\n";
    }
}
