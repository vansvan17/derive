#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> v = {5, 1, 4};
    int &first = v[0];
    for (int i = 0; i < 100; i++) v.push_back(i);       // the vector moves its memory when it grows
    cout << first << "\n";                              // bug: first still points at the old memory
}
