#include <bits/stdc++.h>
using namespace std;

int sign(int x) {
    if (x > 0) return 1;
    if (x < 0) return -1;
}                                                       // bug: nothing is returned for x == 0

int main() {
    int x;
    cin >> x;
    cout << sign(x) << "\n";
}
