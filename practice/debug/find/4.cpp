// Position of the first number >= x in a sorted list (0-based), by hand-written binary search.
// Try:  echo "4 9  1 3 5 7" | ./a
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, x;
    cin >> n >> x;
    vector<int> a(n);
    for (int &v : a) cin >> v;
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi + 1) / 2;
        if (a[mid] >= x) hi = mid - 1;
        else lo = mid;
    }
    cout << lo << "\n";
}
