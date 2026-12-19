// How many subsets does a set of b items have? (b up to 40)
// Try:  echo 40 | ./a
#include <bits/stdc++.h>
using namespace std;

int main() {
    int b;
    cin >> b;
    long long subsets = 1 << b;
    cout << subsets << "\n";
}
