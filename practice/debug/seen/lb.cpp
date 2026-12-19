#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> a = {5, 1, 4, 2};
    cout << (lower_bound(a.begin(), a.end(), 4) - a.begin()) << "\n";  // bug: a is not sorted
    set<int> s = {1, 2, 3};
    auto it = s.find(9);
    cout << *it << "\n";                                               // bug: it is s.end()
}
