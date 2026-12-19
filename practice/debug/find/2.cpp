// Number of pairs among n people.
// Try:  echo 100000 | ./a
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    long long pairs = n * (n - 1) / 2;
    cout << pairs << "\n";
}
