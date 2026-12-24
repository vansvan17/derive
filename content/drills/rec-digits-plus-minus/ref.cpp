#include <bits/stdc++.h>
using namespace std;

string s;
int L;
long long T;

// the digits s[0..pos-1] are used up and the expression so far has value val;
// returns how many ways to finish it from s[pos..] so that the final value is T
long long rec(int pos, long long val) {
    if (pos == L) return val == T ? 1 : 0;
    long long ways = 0, num = 0;
    for (int end = pos + 1; end <= L; end++) {             // next number is s[pos..end-1]
        num = num * 10 + (s[end - 1] - '0');
        if (end - pos > 1 && s[pos] == '0') break;         // leading zero: this and longer ones are illegal
        ways += rec(end, val + num);
        ways += rec(end, val - num);
    }
    return ways;
}

int main() {
    cin >> s >> T;
    L = s.size();
    long long first = 0, ways = 0;                         // the first number has no sign
    for (int end = 1; end <= L; end++) {
        first = first * 10 + (s[end - 1] - '0');
        if (end > 1 && s[0] == '0') break;
        ways += rec(end, first);
    }
    cout << ways << "\n";
    return 0;
}
