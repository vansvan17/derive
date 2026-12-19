// The solution under test: largest sum of a non-empty block of neighbouring numbers.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    long long best = 0, cur = 0;                        // bug: best should start at the first number, not 0
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        cur = max(cur + x, x);
        best = max(best, cur);
    }
    cout << best << "\n";
}
