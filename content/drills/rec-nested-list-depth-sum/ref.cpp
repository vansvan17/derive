#include <bits/stdc++.h>
using namespace std;

string s;
size_t pos = 0;                                // the one global reading position

// s[pos] is the '[' that opens a list of the given depth;
// reads the whole list, leaves pos just after its ']', returns its depth-weighted sum
long long parseList(int depth) {
    pos++;                                     // skip '['
    long long sum = 0;
    if (s[pos] == ']') {                       // empty list
        pos++;
        return 0;
    }
    while (true) {
        if (s[pos] == '[') {
            sum += parseList(depth + 1);       // an item that is a list
        } else {
            bool neg = false;
            if (s[pos] == '-') { neg = true; pos++; }
            long long x = 0;
            while (isdigit(s[pos])) x = x * 10 + (s[pos++] - '0');
            sum += (neg ? -x : x) * depth;     // an item that is a number
        }
        if (s[pos] == ',') pos++;              // step over the comma, then read the next item
        else break;                            // otherwise it is the closing bracket
    }
    pos++;                                     // skip ']'
    return sum;
}

int main() {
    cin >> s;
    cout << parseList(1) << "\n";
    return 0;
}
