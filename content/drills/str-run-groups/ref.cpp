#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    cin >> s;
    int n = s.size();
    string out;
    for (int i = 0; i < n;) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;     // [i, j) is one group; j stops at the next letter or n
        out += s[i];
        out += to_string(j - i);               // the last group is written here too, no special case
        i = j;                                 // jump to the start of the next group
    }
    cout << out << "\n";
    return 0;
}
