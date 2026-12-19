// Prints one small random test. The seed comes from the command line, so test 17 is always the same test.
#include <bits/stdc++.h>
using namespace std;

int main(int argc, char **argv) {
    mt19937 rng(atoi(argv[1]));
    auto rnd = [&](int lo, int hi) { return (int)(rng() % (hi - lo + 1)) + lo; };
    int n = rnd(1, 5);                                  // tiny on purpose: a failing test you can read
    cout << n << "\n";
    for (int i = 0; i < n; i++) cout << rnd(-4, 4) << " \n"[i == n - 1];
}
