#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> a(100, 7);
    sort(a.begin(), a.end(), [](int x, int y) { return x <= y; });   // bug: must be <, never <=
    cout << a[0] << "\n";
}
